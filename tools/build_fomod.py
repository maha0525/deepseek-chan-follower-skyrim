"""Build the multi-language FOMOD package for DeepSeek-chan Follower (JA / EN / ZH-CN).

Replaces only targeted text subrecords (FULL, SHRT, NAM1) in DeepSeek_chan_Follower.esp,
recomputing record and GRUP sizes while keeping all FormIDs and binary payloads identical.
"""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import struct
import xml.etree.ElementTree as ET
import zipfile


MOD_VERSION = "0.15.1"

# Official Skyrim SE vanilla DIAL FULL strings verified from Skyrim.esm + Skyrim - Interface.bsa
# (Simplified Chinese converted directly from official Traditional Chinese strings).
LOCALIZATIONS: dict[str, dict[tuple[bytes, int, bytes], str]] = {
    "ja": {},  # Identity: keep original Japanese ESP byte-for-byte
    "en": {
        (b"RACE", 0x01000804, b"FULL"): "DeepSeek-chan Race",
        (b"ARMO", 0x01000801, b"FULL"): "DeepSeek-chan - Original Appearance",
        (b"NPC_", 0x01000800, b"FULL"): "DeepSeek-chan",
        (b"NPC_", 0x01000800, b"SHRT"): "DeepSeek-chan",
        (b"QUST", 0x010008E1, b"FULL"): "DeepSeek-chan Voice",
        (b"HDPT", 0x0100080C, b"FULL"): "DeepSeek-chan Face",
        # Dialogue choices (official English Skyrim.esm)
        (b"DIAL", 0x010008FE, b"FULL"): "Follow me. I need your help.",
        (b"DIAL", 0x00075083, b"FULL"): "Follow me.",
        (b"DIAL", 0x00075084, b"FULL"): "Wait here.",
        (b"DIAL", 0x00060020, b"FULL"): "I need to trade some things with you.",
        (b"DIAL", 0x0005C80C, b"FULL"): "It's time for us to part ways.",
        (b"DIAL", 0x00026E0E, b"FULL"): "I need you to do something.",
        (b"DIAL", 0x00026DFD, b"FULL"): "No. Never mind.",
        (b"DIAL", 0x00026DFF, b"FULL"): "Yes. Let me show you.",
        # Custom voice subtitles (38 INFO NAM1, ASCII-only for English Skyrim fonts)
        (b"INFO", 0x01000900, b"NAM1"): "Jing!",
        (b"INFO", 0x01000901, b"NAM1"): "Jing jing...",
        (b"INFO", 0x01000902, b"NAM1"): "Jing?",
        (b"INFO", 0x01000903, b"NAM1"): "Jing jing!",
        (b"INFO", 0x01000904, b"NAM1"): "Jing!",
        (b"INFO", 0x01000905, b"NAM1"): "Jing, jing jing!",
        (b"INFO", 0x01000906, b"NAM1"): "Jing, jing jing.",
        (b"INFO", 0x01000907, b"NAM1"): "Oh, jing jing~",
        (b"INFO", 0x01000908, b"NAM1"): "Jing...?",
        (b"INFO", 0x01000909, b"NAM1"): "Jing, jing jing...!",
        (b"INFO", 0x0100090A, b"NAM1"): "Jing jing, jing.",
        (b"INFO", 0x0100090B, b"NAM1"): "Jing...",
        (b"INFO", 0x0100090C, b"NAM1"): "Jing jing~",
        (b"INFO", 0x0100090D, b"NAM1"): "Jing~!",
        (b"INFO", 0x0100090E, b"NAM1"): "Jing?",
        (b"INFO", 0x0100090F, b"NAM1"): "Jing?",
        (b"INFO", 0x01000910, b"NAM1"): "Jing!",
        (b"INFO", 0x01000911, b"NAM1"): "Jing jing...",
        (b"INFO", 0x01000912, b"NAM1"): "Jing, jing jing, jing...!!",
        (b"INFO", 0x01000913, b"NAM1"): "Jing~?",
        (b"INFO", 0x01000914, b"NAM1"): "Jing.",
        (b"INFO", 0x01000915, b"NAM1"): "Jing jing.",
        (b"INFO", 0x01000916, b"NAM1"): "Jing jing jing?",
        (b"INFO", 0x01000917, b"NAM1"): "Jing!",
        (b"INFO", 0x01000918, b"NAM1"): "Jing jing!",
        (b"INFO", 0x01000919, b"NAM1"): "Jing jing jing...!!",
        (b"INFO", 0x0100091A, b"NAM1"): "Jing~!",
        (b"INFO", 0x0100091B, b"NAM1"): "Jing!?",
        (b"INFO", 0x0100091C, b"NAM1"): "Jing jing!",
        (b"INFO", 0x0100091D, b"NAM1"): "Jing? Jing jing jing?",
        (b"INFO", 0x0100091E, b"NAM1"): "Jing... jing jing...",
        (b"INFO", 0x0100091F, b"NAM1"): "Jing... jing...",
        (b"INFO", 0x01000920, b"NAM1"): "Oh...",
        (b"INFO", 0x01000921, b"NAM1"): "Jing! Jing jing~!!!",
        (b"INFO", 0x01000922, b"NAM1"): "Jing jing jing jing~!!!",
        (b"INFO", 0x01000923, b"NAM1"): "Jing~?",
        (b"INFO", 0x01000924, b"NAM1"): "Jing, jing.",
        (b"INFO", 0x01000925, b"NAM1"): "Oh, jing jing~",
    },
    "zh-CN": {
        (b"RACE", 0x01000804, b"FULL"): "大肥鱼 Race",
        (b"ARMO", 0x01000801, b"FULL"): "大肥鱼 - Original Appearance",
        (b"NPC_", 0x01000800, b"FULL"): "大肥鱼",
        (b"NPC_", 0x01000800, b"SHRT"): "大肥鱼",
        (b"QUST", 0x010008E1, b"FULL"): "大肥鱼 Voice",
        (b"HDPT", 0x0100080C, b"FULL"): "大肥鱼 Face",
        # Dialogue choices (Simplified Chinese matching official Skyrim.esm)
        (b"DIAL", 0x010008FE, b"FULL"): "跟着我。我需要你的帮助。",
        (b"DIAL", 0x00075083, b"FULL"): "跟着我。",
        (b"DIAL", 0x00075084, b"FULL"): "在这里等着。",
        (b"DIAL", 0x00060020, b"FULL"): "我要和你交换物品。",
        (b"DIAL", 0x0005C80C, b"FULL"): "是时候分道扬镳了。",
        (b"DIAL", 0x00026E0E, b"FULL"): "我需要你做些事。",
        (b"DIAL", 0x00026DFD, b"FULL"): "不，没事。",
        (b"DIAL", 0x00026DFF, b"FULL"): "对，我来告诉你。",
        # Custom voice subtitles (38 INFO NAM1, Simplified Chinese)
        (b"INFO", 0x01000900, b"NAM1"): "鲸！",
        (b"INFO", 0x01000901, b"NAM1"): "鲸鲸……",
        (b"INFO", 0x01000902, b"NAM1"): "鲸？",
        (b"INFO", 0x01000903, b"NAM1"): "鲸鲸！",
        (b"INFO", 0x01000904, b"NAM1"): "鲸！",
        (b"INFO", 0x01000905, b"NAM1"): "鲸、鲸鲸！",
        (b"INFO", 0x01000906, b"NAM1"): "鲸、鲸鲸",
        (b"INFO", 0x01000907, b"NAM1"): "哦鲸鲸～",
        (b"INFO", 0x01000908, b"NAM1"): "鲸…？",
        (b"INFO", 0x01000909, b"NAM1"): "鲸、鲸鲸…！",
        (b"INFO", 0x0100090A, b"NAM1"): "鲸鲸、鲸",
        (b"INFO", 0x0100090B, b"NAM1"): "鲸……",
        (b"INFO", 0x0100090C, b"NAM1"): "鲸鲸～",
        (b"INFO", 0x0100090D, b"NAM1"): "鲸～！",
        (b"INFO", 0x0100090E, b"NAM1"): "鲸？",
        (b"INFO", 0x0100090F, b"NAM1"): "鲸？",
        (b"INFO", 0x01000910, b"NAM1"): "鲸！",
        (b"INFO", 0x01000911, b"NAM1"): "鲸鲸……",
        (b"INFO", 0x01000912, b"NAM1"): "鲸、鲸鲸、鲸…！！",
        (b"INFO", 0x01000913, b"NAM1"): "鲸～？",
        (b"INFO", 0x01000914, b"NAM1"): "鲸",
        (b"INFO", 0x01000915, b"NAM1"): "鲸鲸",
        (b"INFO", 0x01000916, b"NAM1"): "鲸鲸鲸？",
        (b"INFO", 0x01000917, b"NAM1"): "鲸！",
        (b"INFO", 0x01000918, b"NAM1"): "鲸鲸！",
        (b"INFO", 0x01000919, b"NAM1"): "鲸鲸鲸…！！",
        (b"INFO", 0x0100091A, b"NAM1"): "鲸～！",
        (b"INFO", 0x0100091B, b"NAM1"): "鲸！？",
        (b"INFO", 0x0100091C, b"NAM1"): "鲸鲸！",
        (b"INFO", 0x0100091D, b"NAM1"): "鲸？鲸鲸鲸？",
        (b"INFO", 0x0100091E, b"NAM1"): "鲸…鲸鲸……",
        (b"INFO", 0x0100091F, b"NAM1"): "鲸……鲸…",
        (b"INFO", 0x01000920, b"NAM1"): "哦…",
        (b"INFO", 0x01000921, b"NAM1"): "鲸！鲸鲸～！！！",
        (b"INFO", 0x01000922, b"NAM1"): "鲸鲸鲸鲸～！！！",
        (b"INFO", 0x01000923, b"NAM1"): "鲸～？",
        (b"INFO", 0x01000924, b"NAM1"): "鲸、鲸",
        (b"INFO", 0x01000925, b"NAM1"): "哦鲸鲸～♪",
    },
}


def rewrite_esp(raw: bytes, replacements: dict[tuple[bytes, int, bytes], str]) -> bytes:
    """Rewrite targeted UTF-8 string subrecords and update record/GRUP sizes."""
    applied: set[tuple[bytes, int, bytes]] = set()

    def rewrite_range(start: int, end: int) -> bytes:
        pos = start
        chunks: list[bytes] = []
        while pos < end:
            if pos + 24 > end:
                raise ValueError(f"Truncated header at offset {pos}")
            rtype = raw[pos : pos + 4]
            if rtype == b"GRUP":
                gsize = struct.unpack_from("<I", raw, pos + 4)[0]
                if gsize < 24 or pos + gsize > end:
                    raise ValueError(f"Invalid GRUP size {gsize} at offset {pos}")
                inner = rewrite_range(pos + 24, pos + gsize)
                header = bytearray(raw[pos : pos + 24])
                struct.pack_into("<I", header, 4, 24 + len(inner))
                chunks.append(bytes(header) + inner)
                pos += gsize
            else:
                dsize, flags, fid = struct.unpack_from("<III", raw, pos + 4)
                if pos + 24 + dsize > end:
                    raise ValueError(f"Invalid record size {dsize} at offset {pos}")
                if flags & 0x00040000:
                    raise ValueError(f"Compressed record {rtype!r} 0x{fid:08X} is not supported")
                body = raw[pos + 24 : pos + 24 + dsize]
                new_body = rewrite_subrecords(rtype, fid, body)
                header = bytearray(raw[pos : pos + 24])
                struct.pack_into("<I", header, 4, len(new_body))
                chunks.append(bytes(header) + new_body)
                pos += 24 + dsize
        return b"".join(chunks)

    def rewrite_subrecords(rtype: bytes, fid: int, body: bytes) -> bytes:
        pos = 0
        out: list[bytes] = []
        while pos < len(body):
            if pos + 6 > len(body):
                raise ValueError(f"Truncated subrecord in {rtype!r} 0x{fid:08X}")
            stype = body[pos : pos + 4]
            slen = struct.unpack_from("<H", body, pos + 4)[0]
            pos += 6
            if stype == b"XXXX":
                if slen != 4:
                    raise ValueError("Invalid XXXX subrecord")
                big_len = struct.unpack_from("<I", body, pos)[0]
                pos += 4
                stype2 = body[pos : pos + 4]
                pos += 6
                sdata = body[pos : pos + big_len]
                pos += big_len
                out.append(b"XXXX" + struct.pack("<HI", 4, big_len) + stype2 + struct.pack("<H", 0) + sdata)
                continue
            sdata = body[pos : pos + slen]
            pos += slen
            key = (rtype, fid, stype)
            if key in replacements:
                encoded = replacements[key].encode("utf-8") + b"\x00"
                if len(encoded) > 0xFFFF:
                    raise ValueError(f"Replacement string too long for {key}")
                out.append(stype + struct.pack("<H", len(encoded)) + encoded)
                applied.add(key)
            else:
                out.append(stype + struct.pack("<H", slen) + sdata)
        return b"".join(out)

    result = rewrite_range(0, len(raw))
    missing = set(replacements) - applied
    if missing:
        raise ValueError(f"Unmatched localization keys: {sorted(missing)}")
    return result


def inspect_esp(raw: bytes) -> list[tuple[bytes, int, list[tuple[bytes, bytes]]]]:
    """Parse an ESP into a flat list of (rtype, form_id, [(subrecord_tag, subrecord_data)])."""
    records: list[tuple[bytes, int, list[tuple[bytes, bytes]]]] = []

    def walk(start: int, end: int) -> None:
        pos = start
        while pos < end:
            rtype = raw[pos : pos + 4]
            if rtype == b"GRUP":
                gsize = struct.unpack_from("<I", raw, pos + 4)[0]
                assert gsize >= 24 and pos + gsize <= end
                walk(pos + 24, pos + gsize)
                pos += gsize
            else:
                dsize, flags, fid = struct.unpack_from("<III", raw, pos + 4)
                assert pos + 24 + dsize <= end
                assert not (flags & 0x00040000)
                body = raw[pos + 24 : pos + 24 + dsize]
                subs: list[tuple[bytes, bytes]] = []
                p = 0
                while p < len(body):
                    st = body[p : p + 4]
                    sl = struct.unpack_from("<H", body, p + 4)[0]
                    p += 6
                    subs.append((st, body[p : p + sl]))
                    p += sl
                assert p == len(body)
                records.append((rtype, fid, subs))
                pos += 24 + dsize
        assert pos == end

    walk(0, len(raw))
    return records


def verify_esp_variant(original: bytes, variant: bytes, lang: str, replacements: dict[tuple[bytes, int, bytes], str]) -> None:
    orig_recs = inspect_esp(original)
    var_recs = inspect_esp(variant)
    assert len(orig_recs) == len(var_recs), f"{lang}: record count mismatch"
    if not replacements:
        assert original == variant, f"{lang}: identity rewrite must be byte-identical"
    for (rt1, fid1, subs1), (rt2, fid2, subs2) in zip(orig_recs, var_recs, strict=True):
        assert (rt1, fid1) == (rt2, fid2), f"{lang}: record order/id mismatch"
        assert len(subs1) == len(subs2), f"{lang}: subrecord count mismatch in {rt1!r} 0x{fid1:08X}"
        for (st1, sd1), (st2, sd2) in zip(subs1, subs2, strict=True):
            assert st1 == st2
            key = (rt1, fid1, st1)
            if key in replacements:
                expected = replacements[key].encode("utf-8") + b"\x00"
                assert sd2 == expected, f"{lang}: mismatch at {key}"
            else:
                assert sd1 == sd2, f"{lang}: unexpected binary diff at {key}"
            is_text = (rt1 != b"CELL" and st2 in (b"FULL", b"SHRT", b"DESC")) or (rt1 == b"INFO" and st2 == b"NAM1")
            if lang == "en" and rt1 != b"TES4" and is_text:
                text = sd2.rstrip(b"\x00").decode("utf-8")
                assert text.isascii(), f"en: non-ASCII text in {key}: {text!r}"
            if lang == "zh-CN" and rt1 != b"TES4" and is_text:
                text = sd2.rstrip(b"\x00").decode("utf-8")
                assert "鯨" not in text and "魚" not in text, f"zh-CN: traditional char left in {key}: {text!r}"


INFO_XML = f"""<?xml version="1.0" encoding="utf-8"?>
<fomod>
  <Name>DeepSeek-chan Follower</Name>
  <Author>まはー (maha0525)</Author>
  <Version>{MOD_VERSION}</Version>
  <Website>https://github.com/maha0525/deepseek-chan-follower-skyrim</Website>
  <Description>DeepSeek-chan follower MOD for Skyrim SE/AE with Japanese, English, and Simplified Chinese ESP language options.</Description>
</fomod>
"""

MODULE_CONFIG_XML = """<?xml version="1.0" encoding="utf-8"?>
<config xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
        xsi:noNamespaceSchemaLocation="http://qconsulting.ca/fo3/ModConfig5.0.xsd">
  <moduleName>DeepSeek-chan Follower</moduleName>
  <moduleImage path="fomod/preview.jpg" />
  <requiredInstallFiles>
    <folder source="common" destination="" priority="0" />
  </requiredInstallFiles>
  <installSteps order="Explicit">
    <installStep name="Language / 言語 / 语言">
      <optionalFileGroups order="Explicit">
        <group name="Select Language / 言語を選択 / 选择语言" type="SelectExactlyOne">
          <plugins order="Explicit">
            <plugin name="日本語 (Japanese)">
              <description>日本語版 Skyrim SE / AE 向けプラグインをインストールします。&#10;・フォロワー名：大肥魚&#10;・鳴き声字幕：鯨！ / 哦鯨鯨～♪&#10;・会話選択肢：日本語</description>
              <image path="fomod/preview.jpg" />
              <files>
                <file source="esp/ja/DeepSeek_chan_Follower.esp" destination="DeepSeek_chan_Follower.esp" priority="1" />
              </files>
              <typeDescriptor>
                <type name="Optional" />
              </typeDescriptor>
            </plugin>
            <plugin name="English">
              <description>Installs the English plugin for Skyrim SE / AE.&#10;- Follower Name: DeepSeek-chan&#10;- Subtitles: Jing! / Oh, jing jing~&#10;- Follower dialogue choices: English (vanilla)</description>
              <image path="fomod/preview.jpg" />
              <files>
                <file source="esp/en/DeepSeek_chan_Follower.esp" destination="DeepSeek_chan_Follower.esp" priority="1" />
              </files>
              <typeDescriptor>
                <type name="Optional" />
              </typeDescriptor>
            </plugin>
            <plugin name="简体中文 (Simplified Chinese)">
              <description>安装适用于简体中文 Skyrim SE / AE 的插件。&#10;・随从名称：大肥鱼&#10;・语音字幕：鲸！ / 哦鲸鲸～♪&#10;・对话选项：简体中文</description>
              <image path="fomod/preview.jpg" />
              <files>
                <file source="esp/zh-CN/DeepSeek_chan_Follower.esp" destination="DeepSeek_chan_Follower.esp" priority="1" />
              </files>
              <typeDescriptor>
                <type name="Optional" />
              </typeDescriptor>
            </plugin>
          </plugins>
        </group>
      </optionalFileGroups>
    </installStep>
  </installSteps>
</config>
"""


def build_fomod(source_zip: Path, repo_root: Path, output_zip: Path) -> None:
    # Validate XML syntax first
    ET.fromstring(INFO_XML.encode("utf-8"))
    module_root = ET.fromstring(MODULE_CONFIG_XML.encode("utf-8"))

    with zipfile.ZipFile(source_zip, "r") as zin:
        orig_esp = zin.read("DeepSeek_chan_Follower.esp")
        esps: dict[str, bytes] = {}
        for lang, replacements in LOCALIZATIONS.items():
            variant = rewrite_esp(orig_esp, replacements)
            verify_esp_variant(orig_esp, variant, lang, replacements)
            esps[lang] = variant

        output_zip.parent.mkdir(parents=True, exist_ok=True)
        readme_key = "vrm2skyrim/deepseek_chan_follower/README.txt"
        with zipfile.ZipFile(output_zip, "w", compression=zipfile.ZIP_DEFLATED) as zout:
            # FOMOD metadata and preview image
            zout.writestr("fomod/info.xml", INFO_XML.encode("utf-8"))
            zout.writestr("fomod/ModuleConfig.xml", MODULE_CONFIG_XML.encode("utf-8"))
            zout.write(repo_root / "docs/images/preview-whiterun.jpg", "fomod/preview.jpg")

            # Language-specific ESPs
            for lang, data in esps.items():
                zout.writestr(f"esp/{lang}/DeepSeek_chan_Follower.esp", data)

            # Shared assets under common/
            for info in zin.infolist():
                if info.filename == "DeepSeek_chan_Follower.esp":
                    continue
                data = zin.read(info.filename)
                if info.filename == readme_key:
                    text = data.decode("utf-8")
                    text = text.replace("Bottled Shaders 1.0.22", "Bottled Shaders 2.0.7")
                    data = text.encode("utf-8")
                new_info = zipfile.ZipInfo(f"common/{info.filename}", date_time=info.date_time)
                new_info.compress_type = zipfile.ZIP_DEFLATED
                zout.writestr(new_info, data)

            zout.write(repo_root / "LICENSE", "common/vrm2skyrim/deepseek_chan_follower/LICENSE")
            zout.write(
                repo_root / "THIRD_PARTY_NOTICES.md",
                "common/vrm2skyrim/deepseek_chan_follower/THIRD_PARTY_NOTICES.md",
            )

    # Verify the built ZIP and every FOMOD source/image reference
    with zipfile.ZipFile(output_zip, "r") as zchk:
        assert zchk.testzip() is None, "ZIP integrity check failed"
        names = set(zchk.namelist())
        for elem in module_root.iter():
            if elem.tag == "file":
                src = elem.attrib["source"].replace("\\", "/")
                assert src in names, f"FOMOD file missing in ZIP: {src}"
            elif elem.tag == "folder":
                prefix = elem.attrib["source"].replace("\\", "/").rstrip("/") + "/"
                assert any(n.startswith(prefix) for n in names), f"FOMOD folder missing in ZIP: {prefix}"
            elif elem.tag in ("image", "moduleImage"):
                img = elem.attrib["path"].replace("\\", "/")
                assert img in names, f"FOMOD image missing in ZIP: {img}"
        assert zchk.read("esp/ja/DeepSeek_chan_Follower.esp") == orig_esp
        print(f"Built FOMOD ZIP: {output_zip} ({output_zip.stat().st_size} B, {len(names)} files)")
        for lang in ("ja", "en", "zh-CN"):
            blob = zchk.read(f"esp/{lang}/DeepSeek_chan_Follower.esp")
            print(f"  esp/{lang}/DeepSeek_chan_Follower.esp: {len(blob)} B, sha256={hashlib.sha256(blob).hexdigest()[:16]}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--source-zip",
        type=Path,
        default=Path(r"D:\Download\DeepSeek_chan_Follower-VRM2Skyrim-0.15.0.zip"),
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
    )
    parser.add_argument(
        "--output-zip",
        type=Path,
        default=Path(__file__).resolve().parents[1]
        / f".release-staging/DeepSeek_chan_Follower-VRM2Skyrim-{MOD_VERSION}.zip",
    )
    args = parser.parse_args()
    build_fomod(args.source_zip, args.repo_root, args.output_zip)


if __name__ == "__main__":
    main()
