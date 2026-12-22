"""Read-only PC Dark Souls III SL2 inspector. Requires cryptography.
Run: python ds3_readonly.py DS30000.sl2
No raw save, Steam ID, character name, or decrypted bytes are emitted.
"""
import argparse
import hashlib
import json
import struct
from pathlib import Path

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KEY = bytes.fromhex("FD464D695E69A39A10E319A7ACE8B7FA")
MAP_BLOCKS = {1300:3, 1301:4, 1310:5, 1320:7, 1330:9, 1341:11, 1350:12,
              1370:15, 1380:16, 1390:17, 1400:18, 1410:19, 1450:20,
              1500:23, 1510:24, 1511:25}
BOSS_FLAGS = (13000800,13000830,13000890,13010800,13100800,13200800,13200850,
              13300800,13300850,13410830,13500800,13700800,13700850,13800800,
              13800830,13900800,14000800,14000830,14100800,14500800,14500860,
              15000800,15100800,15100850,15110800)
ATTRS = ("vigor", "attunement", "endurance", "strength", "dexterity",
         "intelligence", "faith", "luck")
CLASSES = ("Knight", "Mercenary", "Warrior", "Herald", "Thief", "Assassin",
           "Sorcerer", "Pyromancer", "Cleric", "Deprived")

def u(data, offset):
    return struct.unpack_from("<I", data, offset)[0]

def need(condition, message):
    if not condition:
        raise ValueError(message)

def decrypt_entries(data):
    need(data[:4] == b"BND4" and len(data) >= 448, "Unsupported SL2 container")
    need(u(data,12) == 12, "Unexpected entry count")
    entries = []
    end = 768
    for i in range(12):
        size, offset = struct.unpack_from("<QI", data, 64 + 32*i + 8)
        need(offset == end and size >= 48 and offset + size <= len(data),
             f"Invalid entry layout: {i}")
        expected = 0xC0030 if i < 10 else (0x60030 if i == 10 else 0x100040)
        need(size == expected, f"Unexpected entry size: {i}")
        chunk = data[offset:offset+size]
        need(hashlib.md5(chunk[16:]).digest() == chunk[:16], f"MD5 mismatch: {i}")
        ctx = Cipher(algorithms.AES(KEY), modes.CBC(chunk[16:32])).decryptor()
        plain = ctx.update(chunk[32:]) + ctx.finalize()
        need(u(plain,0) + 16 == len(plain), f"Invalid plaintext length: {i}")
        entries.append(plain)
        end = offset + size
    need(end == len(data), "Unexpected trailing bytes")
    return entries

def parse_slot(data, menu, slot):
    need(u(data,4) == 0x62, "Unsupported slot format version")
    p = u(data,0x10) + 4
    for _ in range(6144):
        handle = u(data,p)
        p += 60 if handle >> 28 in (8,9) else 8
    attrs = dict(zip(ATTRS, struct.unpack_from("<8I", data,p+0x34)))
    attrs["vitality"] = u(data,p+0x5c)
    level = u(data,p+0x60)
    summary = 0x10a2 + slot*0x22a
    play = u(data,0x0c)
    need(sum(attrs.values())-89 == level == u(menu,summary+0x22), "Level mismatch")
    need(play//1000 == u(menu,summary+0x26), "Playtime mismatch")
    need(u(data,p+0x68) == u(menu,summary+0x2a), "Soul memory mismatch")
    need(u(data,8) == u(menu,summary+0x2e), "Map mismatch")
    need(data[p+0x78:p+0x9a] == menu[summary:summary+0x22], "Name mismatch")
    inventory = p+0x318
    items = []
    for section, count in (("common",0x780),("key",0x80),("other",0x80)):
        for k in range(count):
            handle, item_id, quantity, _ = struct.unpack_from("<4I",data,inventory+4+k*16)
            if handle and item_id != 0xffffffff and quantity:
                items.append({"section":section, "id":f"{item_id:08X}", "quantity":quantity})
        inventory += 4+count*16
    equip = struct.unpack_from("<22I",data,p+0x264)
    spells = [u(data,p+0x318+0x8810+i*8) for i in range(14)]
    flagbase = u(data,0x38)+4
    def flag(f):
        block = MAP_BLOCKS[f//10000]
        k = f%10000
        offset = flagbase + block*1280 + (k//1000)*128 + ((k%1000)//32)*4
        return bool(u(data,offset)&(1<<(31-k%32)))
    class_id = data[p+0x9e]
    need(class_id < len(CLASSES), "Unknown class")
    return {
        "slot":slot, "class":CLASSES[class_id], "level":level,
        "play_seconds":play//1000, "ng_cycle":u(data,u(data,0x30)+4),
        "map_key":f"{u(data,8):08X}", "place_id":u(menu,summary+0x32),
        "souls":u(data,p+0x64), "soul_memory":u(data,p+0x68),
        "attributes":attrs, "hp":[u(data,p+8),u(data,p+12),u(data,p+16)],
        "fp":[u(data,p+20),u(data,p+28)], "stamina":[u(data,p+36),u(data,p+44)],
        "equipment_ids":[None if x==0xffffffff else x for x in equip],
        "attuned_spell_ids":[x for x in spells if x!=0xffffffff],
        "held_items":items, "defeated_boss_flags":[f for f in BOSS_FLAGS if flag(f)],
        "selected_map_flags":{str(f):flag(f) for f in (14000000,14000001,14000002,14000816)}
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("save",type=Path)
    args = parser.parse_args()
    entries = decrypt_entries(args.save.read_bytes())
    menu = entries[10]
    result = {"md5_entries_verified":len(entries), "slots":[
        parse_slot(entries[i],menu,i) for i in range(10) if menu[0x1098+i]==1]}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
