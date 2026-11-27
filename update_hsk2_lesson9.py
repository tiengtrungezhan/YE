import json
import os
import subprocess

# 13 vocabulary items for HSK2 Lesson 9
lesson9_vocab = [
    {
        "hanzi": "坏",
        "pinyin": "huài",
        "meaning": "hỏng, hư, xấu",
        "lesson": "9",
        "type": "Tính từ / Động từ",
        "ex_cn": "我的手机坏了，我想去买一个新手机。",
        "ex_py": "Wǒ de shǒujī huài le, wǒ xiǎng qù mǎi yí gè xīn shǒujī.",
        "ex_vn": "Điện thoại của tôi hỏng rồi, tôi muốn đi mua một chiếc điện thoại mới."
    },
    {
        "hanzi": "旁边",
        "pinyin": "pángbiān",
        "meaning": "bên cạnh",
        "lesson": "9",
        "type": "Phương vị từ",
        "ex_cn": "学校旁边有一个饭馆，那里的菜很好吃。",
        "ex_py": "Xuéxiào pángbiān yǒu yí gè fànguǎn, nàli de cài hěn hǎochī.",
        "ex_vn": "Bên cạnh trường học có một nhà hàng, món ăn ở đó rất ngon."
    },
    {
        "hanzi": "男孩儿",
        "pinyin": "nánháir",
        "meaning": "con trai, cậu bé",
        "lesson": "9",
        "type": "Danh từ",
        "ex_cn": "旁边那个男孩儿是我的弟弟。",
        "ex_py": "Pángbiān nàge nánháir shì wǒ de dìdi.",
        "ex_vn": "Cậu bé ở bên cạnh kia là em trai của tôi."
    },
    {
        "hanzi": "这样",
        "pinyin": "zhèyàng",
        "meaning": "như thế này, như vậy",
        "lesson": "9",
        "type": "Đại từ",
        "ex_cn": "我觉得这样很好，我们一起去吧。",
        "ex_py": "Wǒ juéde zhèyàng hěn hǎo, wǒmen yìqǐ qù ba.",
        "ex_vn": "Tôi thấy như thế này rất tốt, chúng ta cùng đi đi."
    },
    {
        "hanzi": "个子",
        "pinyin": "gèzi",
        "meaning": "vóc dáng, chiều cao",
        "lesson": "9",
        "type": "Danh từ",
        "ex_cn": "我哥哥的个子很高。",
        "ex_py": "Wǒ gēge de gèzi hěn gāo.",
        "ex_vn": "Vóc dáng của anh trai tôi rất cao."
    },
    {
        "hanzi": "那么",
        "pinyin": "nàme",
        "meaning": "như thế, như vậy",
        "lesson": "9",
        "type": "Đại từ / Phó từ",
        "ex_cn": "今天天气那么冷，我们打车去吧。",
        "ex_py": "Jīntiān tiānqì nàme lěng, wǒmen dǎchē qù ba.",
        "ex_vn": "Hôm nay thời tiết lạnh như thế, chúng ta bắt taxi đi đi."
    },
    {
        "hanzi": "高",
        "pinyin": "gāo",
        "meaning": "cao",
        "lesson": "9",
        "type": "Tính từ",
        "ex_cn": "那个男孩儿的个子比我哥哥还高。",
        "ex_py": "Nàge nánháir de gèzi bǐ wǒ gēge hái gāo.",
        "ex_vn": "Cậu bé kia cao hơn cả anh trai tôi."
    },
    {
        "hanzi": "门口",
        "pinyin": "ménkǒu",
        "meaning": "cổng, cửa ra vào",
        "lesson": "9",
        "type": "Danh từ",
        "ex_cn": "我在学校门口等你一会儿。",
        "ex_py": "Wǒ zài xuéxiào ménkǒu děng nǐ yíhuìr.",
        "ex_vn": "Tôi đợi bạn một lát ở cổng trường nhé."
    },
    {
        "hanzi": "咖啡",
        "pinyin": "kāfēi",
        "meaning": "cà phê",
        "lesson": "9",
        "type": "Danh từ",
        "ex_cn": "我想去旁边那个店买一杯咖啡。",
        "ex_py": "Wǒ xiǎng qù pángbiān nàge diàn mǎi yì bēi kāfēi.",
        "ex_vn": "Tôi muốn đi quán bên cạnh kia mua một ly cà phê."
    },
    {
        "hanzi": "离",
        "pinyin": "lí",
        "meaning": "cách (khoảng cách)",
        "lesson": "9",
        "type": "Giới từ",
        "ex_cn": "我家离公司不远，坐公交车二十分钟就到了。",
        "ex_py": "Wǒ jiā lí gōngsī bù yuǎn, zuò gōngjiāochē èrshí fēnzhōng jiù dào le.",
        "ex_vn": "Nhà tôi cách công ty không xa, đi xe buýt 20 phút là tới rồi."
    },
    {
        "hanzi": "近",
        "pinyin": "jìn",
        "meaning": "gần",
        "lesson": "9",
        "type": "Tính từ",
        "ex_cn": "学校离我家很近，我每天走路去上课。",
        "ex_py": "Xuéxiào lí wǒ jiā hěn jìn, wǒ měitiān zǒulù qù shàngkè.",
        "ex_vn": "Trường học cách nhà tôi rất gần, ngày nào tôi cũng đi bộ đi học."
    },
    {
        "hanzi": "走路",
        "pinyin": "zǒulù",
        "meaning": "đi bộ",
        "lesson": "9",
        "type": "Động từ",
        "ex_cn": "酒店离车站很近，我们走路过去吧。",
        "ex_py": "Jiǔdiàn lí chēzhàn hěn jìn, wǒmen zǒulù guòqù ba.",
        "ex_vn": "Khách sạn cách bến xe rất gần, chúng ta đi bộ sang đó đi."
    },
    {
        "hanzi": "周",
        "pinyin": "zhōu",
        "meaning": "tuần",
        "lesson": "9",
        "type": "Danh từ / Lượng từ",
        "ex_cn": "我每周都跟朋友一起去打篮球。",
        "ex_py": "Wǒ měi zhōu dōu gēn péngyou yìqǐ qù dǎ lánqiú.",
        "ex_vn": "Tuần nào tôi cũng cùng bạn đi chơi bóng rổ."
    }
]

def main():
    hsk2_path = 'hsk2_vocab_data.json'
    with open(hsk2_path, 'r', encoding='utf-8') as f:
        vocab_data = json.load(f)

    # Filter out old lesson 9 items
    vocab_data = [item for item in vocab_data if str(item.get('lesson')) != '9']

    # Find insertion index (after lesson 8 items)
    insert_idx = 0
    for idx, item in enumerate(vocab_data):
        if str(item.get('lesson')) == '8':
            insert_idx = idx + 1

    # Insert new lesson 9 items
    vocab_data[insert_idx:insert_idx] = lesson9_vocab

    with open(hsk2_path, 'w', encoding='utf-8') as f:
        json.dump(vocab_data, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã cập nhật {hsk2_path} với {len(lesson9_vocab)} từ vựng HSK 2 Bài 9.")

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

    print("🎉 Hoàn tất toàn bộ cập nhật HSK 2 Bài 9!")

if __name__ == '__main__':
    main()
