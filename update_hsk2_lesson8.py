import json
import os
import subprocess

# 14 vocabulary items for HSK2 Lesson 8
lesson8_vocab = [
    {
        "hanzi": "手表",
        "pinyin": "shǒubiǎo",
        "meaning": "đồng hồ đeo tay",
        "lesson": "8",
        "type": "Danh từ",
        "ex_cn": "这两块手表怎么样？",
        "ex_py": "Zhè liǎng kuài shǒubiǎo zěnmeyàng?",
        "ex_vn": "Hai chiếc đồng hồ đeo tay này thế nào?"
    },
    {
        "hanzi": "左边",
        "pinyin": "zuǒbian",
        "meaning": "bên trái",
        "lesson": "8",
        "type": "Phương vị từ",
        "ex_cn": "左边的书包是我的。",
        "ex_py": "Zuǒbian de shūbāo shì wǒ de.",
        "ex_vn": "Chiếc cặp sách ở bên trái là của tôi."
    },
    {
        "hanzi": "比",
        "pinyin": "bǐ",
        "meaning": "so với, hơn (dùng trong câu so sánh)",
        "lesson": "8",
        "type": "Giới từ",
        "ex_cn": "今年的冬天比去年的冷得多。",
        "ex_py": "Jīnnián de dōngtiān bǐ qùnián de lěng de duō.",
        "ex_vn": "Mùa đông năm nay lạnh hơn năm ngoái nhiều."
    },
    {
        "hanzi": "右边",
        "pinyin": "yòubian",
        "meaning": "bên phải",
        "lesson": "8",
        "type": "Phương vị từ",
        "ex_cn": "我也觉得左边的比右边的好看。",
        "ex_py": "Wǒ yě juéde zuǒbian de bǐ yòubian de hǎokàn.",
        "ex_vn": "Tôi cũng thấy cái bên trái đẹp hơn cái bên phải."
    },
    {
        "hanzi": "记得",
        "pinyin": "jìde",
        "meaning": "nhớ, nhớ được",
        "lesson": "8",
        "type": "Động từ",
        "ex_cn": "我记得你是在美国上大学的。",
        "ex_py": "Wǒ jìde nǐ shì zài Měiguó shàng dàxué de.",
        "ex_vn": "Tôi nhớ bạn học đại học ở Mỹ."
    },
    {
        "hanzi": "爱情片",
        "pinyin": "àiqíngpiàn",
        "meaning": "phim tình cảm",
        "lesson": "8",
        "type": "Danh từ",
        "ex_cn": "女孩子都喜欢看爱情片。",
        "ex_py": "Nǚháizi dōu xǐhuan kàn àiqíngpiàn.",
        "ex_vn": "Con gái đều thích xem phim tình cảm."
    },
    {
        "hanzi": "有意思",
        "pinyin": "yǒu yìsi",
        "meaning": "hay, thú vị, có ý nghĩa",
        "lesson": "8",
        "type": "Tính từ / Cụm từ",
        "ex_cn": "我看网上说这个电影比那个爱情片更有意思。",
        "ex_py": "Wǒ kàn wǎngshang shuō zhège diànyǐng bǐ nàge àiqíngpiàn gèng yǒu yìsi.",
        "ex_vn": "Tôi xem trên mạng thấy nói bộ phim này hay hơn bộ phim tình cảm kia."
    },
    {
        "hanzi": "点",
        "pinyin": "diǎn",
        "meaning": "gọi (món ăn, đồ uống)",
        "lesson": "8",
        "type": "Động từ",
        "ex_cn": "这是菜单，请点菜。",
        "ex_py": "Zhè shì càidān, qǐng diǎn cài.",
        "ex_vn": "Đây là thực đơn, mời gọi món."
    },
    {
        "hanzi": "虽然",
        "pinyin": "suīrán",
        "meaning": "tuy, mặc dù",
        "lesson": "8",
        "type": "Liên từ",
        "ex_cn": "虽然这部电影不太有意思，但是我还想看。",
        "ex_py": "Suīrán zhè bù diànyǐng bú tài yǒu yìsi, dànshì wǒ hái xiǎng kàn.",
        "ex_vn": "Tuy bộ phim này không hay lắm, nhưng tôi vẫn muốn xem."
    },
    {
        "hanzi": "但是",
        "pinyin": "dànshì",
        "meaning": "nhưng, nhưng mà",
        "lesson": "8",
        "type": "Liên từ",
        "ex_cn": "虽然妻子忘了今天是自己的生日，但是丈夫记得。",
        "ex_py": "Suīrán qīzi wàng le jīntiān shì zìjǐ de shēngrì, dànshì zhàngfu jìde.",
        "ex_vn": "Tuy người vợ quên mất hôm nay là sinh nhật mình, nhưng người chồng vẫn nhớ."
    },
    {
        "hanzi": "花",
        "pinyin": "huā",
        "meaning": "tiêu, chi tiêu, tốn (tiền, thời gian)",
        "lesson": "8",
        "type": "Động từ",
        "ex_cn": "今天花了不少钱吧？",
        "ex_py": "Jīntiān huā le bù shǎo qián ba?",
        "ex_vn": "Hôm nay tiêu không ít tiền nhỉ?"
    },
    {
        "hanzi": "妻子",
        "pinyin": "qīzi",
        "meaning": "vợ",
        "lesson": "8",
        "type": "Danh từ",
        "ex_cn": "我忘了今天是我妻子的生日。",
        "ex_py": "Wǒ wàng le jīntiān shì wǒ qīzi de shēngrì.",
        "ex_vn": "Tôi quên mất hôm nay là sinh nhật vợ tôi."
    },
    {
        "hanzi": "丈夫",
        "pinyin": "zhàngfu",
        "meaning": "chồng",
        "lesson": "8",
        "type": "Danh từ",
        "ex_cn": "我丈夫在饭馆当厨师。",
        "ex_py": "Wǒ zhàngfu zài fànguǎn dāng chúshī.",
        "ex_vn": "Chồng tôi làm đầu bếp ở nhà hàng."
    },
    {
        "hanzi": "饭馆",
        "pinyin": "fànguǎn",
        "meaning": "quán ăn, nhà hàng",
        "lesson": "8",
        "type": "Danh từ",
        "ex_cn": "我请你去饭馆吃饭。",
        "ex_py": "Wǒ qǐng nǐ qù fànguǎn chīfàn.",
        "ex_vn": "Tôi mời bạn đi nhà hàng ăn cơm."
    }
]

def main():
    hsk2_path = 'hsk2_vocab_data.json'
    with open(hsk2_path, 'r', encoding='utf-8') as f:
        vocab_data = json.load(f)

    # Filter out old lesson 8 items
    vocab_data = [item for item in vocab_data if str(item.get('lesson')) != '8']

    # Find insertion index (after lesson 7 items)
    insert_idx = 0
    for idx, item in enumerate(vocab_data):
        if str(item.get('lesson')) == '7':
            insert_idx = idx + 1

    # Insert new lesson 8 items
    vocab_data[insert_idx:insert_idx] = lesson8_vocab

    with open(hsk2_path, 'w', encoding='utf-8') as f:
        json.dump(vocab_data, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã cập nhật {hsk2_path} với {len(lesson8_vocab)} từ vựng HSK 2 Bài 8.")

    # Update all_hanzi.json
    all_hanzi_chars = set()
    for lvl in range(1, 7):
        v_file = f'hsk{lvl}_vocab_data.json'
        if os.path.exists(v_file):
            with open(v_file, 'r', encoding='utf-8') as vf:
                v_data = json.load(vf)
                for item in v_data:
                    for char in item['hanzi']:
                        if '\u4e00' <= char <= '\u9fff':
                            all_hanzi_chars.add(char)

    all_hanzi_list = sorted(list(all_hanzi_chars))
    with open('all_hanzi.json', 'w', encoding='utf-8') as f:
        json.dump(all_hanzi_list, f, ensure_ascii=False)
    print(f"✅ Đã cập nhật all_hanzi.json: {len(all_hanzi_list)} ký tự chữ Hán.")

    # Regenerate HSK 2 game pages via generate_hsk2_games.py
    print("🚀 Đang chạy generate_hsk2_games.py...")
    subprocess.run(['python3', 'generate_hsk2_games.py'], check=True)

    # Regenerate via generate_games.py
    print("🚀 Đang chạy generate_games.py cho HSK 2...")
    from generate_games import generate_hsk_games
    generate_hsk_games(2)

    print("🎉 Hoàn tất toàn bộ cập nhật HSK 2 Bài 8!")

if __name__ == '__main__':
    main()
