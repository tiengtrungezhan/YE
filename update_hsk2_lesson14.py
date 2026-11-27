import json
import os
import subprocess

# 12 vocabulary items for HSK2 Lesson 14
lesson14_vocab = [
    {
        "hanzi": "站",
        "pinyin": "zhàn",
        "meaning": "đứng",
        "lesson": "14",
        "type": "Động từ",
        "ex_cn": "那个男孩儿正站在学校门口呢。",
        "ex_py": "Nàge nánháir zhèng zhàn zài xuéxiào ménkǒu ne.",
        "ex_vn": "Cậu bé kia đang đứng ở cổng trường đấy."
    },
    {
        "hanzi": "包",
        "pinyin": "bāo",
        "meaning": "gói, bọc; cái túi, cái bao",
        "lesson": "14",
        "type": "Động từ / Danh từ",
        "ex_cn": "过年时，我经常跟奶奶一起包饺子。",
        "ex_py": "Guònián shí, wǒ jīngcháng gēn nǎinai yìqǐ bāo jiǎozi.",
        "ex_vn": "Lúc đón Tết, tôi thường xuyên cùng bà nội gói sủi cảo."
    },
    {
        "hanzi": "过年",
        "pinyin": "guònián",
        "meaning": "đón Tết, ăn Tết",
        "lesson": "14",
        "type": "Động từ",
        "ex_cn": "一个人过年太没意思了，你来我家过年吧。",
        "ex_py": "Yí gè rén guònián tài méiyìsi le, nǐ lái wǒ jiā guònián ba.",
        "ex_vn": "Một mình ăn Tết chán quá đi mất, bạn đến nhà tôi ăn Tết đi."
    },
    {
        "hanzi": "没意思",
        "pinyin": "méiyìsi",
        "meaning": "chán, vô vị, không thú vị",
        "lesson": "14",
        "type": "Tính từ / Cụm từ",
        "ex_cn": "这个电影真没意思，我们出去打球吧。",
        "ex_py": "Zhège diànyǐng zhēn méiyìsi, wǒmen chūqù dǎ qiú ba.",
        "ex_vn": "Bộ phim này thật vô vị, chúng ta ra ngoài chơi bóng đi."
    },
    {
        "hanzi": "位",
        "pinyin": "wèi",
        "meaning": "vị (lượng từ lịch sự chỉ người)",
        "lesson": "14",
        "type": "Lượng từ",
        "ex_cn": "那位女士是我们班的新中文老师。",
        "ex_py": "Nà wèi nǚshì shì wǒmen bān de xīn Zhōngwén lǎoshī.",
        "ex_vn": "Vị nữ kia là cô giáo tiếng Trung mới của lớp chúng tôi."
    },
    {
        "hanzi": "前面",
        "pinyin": "qiánmian",
        "meaning": "phía trước, đằng trước",
        "lesson": "14",
        "type": "Phương vị từ",
        "ex_cn": "前面那个白色的楼就是地铁站。",
        "ex_py": "Qiánmian nàge báisè de lóu jiùshì dìtiězhàn.",
        "ex_vn": "Tòa nhà màu trắng ở phía trước kia chính là ga tàu điện ngầm."
    },
    {
        "hanzi": "房子",
        "pinyin": "fángzi",
        "meaning": "ngôi nhà, căn nhà",
        "lesson": "14",
        "type": "Danh từ",
        "ex_cn": "我爸爸妈妈在医院旁边买了一个新房子。",
        "ex_py": "Wǒ bàba māma zài yīyuàn pángbiān mǎi le yí gè xīn fángzi.",
        "ex_vn": "Bố mẹ tôi đã mua một căn nhà mới ở bên cạnh bệnh viện."
    },
    {
        "hanzi": "小孩儿",
        "pinyin": "xiǎoháir",
        "meaning": "trẻ con, em bé",
        "lesson": "14",
        "type": "Danh từ",
        "ex_cn": "那几个小孩儿正在前面踢足球呢。",
        "ex_py": "Nà jǐ gè xiǎoháir zhèngzài qiánmian tī zúqiú ne.",
        "ex_vn": "Mấy đứa trẻ kia đang đá bóng ở phía trước đấy."
    },
    {
        "hanzi": "女孩儿",
        "pinyin": "nǚháir",
        "meaning": "con gái, cô bé",
        "lesson": "14",
        "type": "Danh từ",
        "ex_cn": "那个穿红色衣服的女孩儿很漂亮。",
        "ex_py": "Nàge chuān hóngsè yīfu de nǚháir hěn piàoliang.",
        "ex_vn": "Cô bé mặc bộ quần áo màu đỏ kia rất xinh đẹp."
    },
    {
        "hanzi": "姓",
        "pinyin": "xìng",
        "meaning": "họ (tên họ)",
        "lesson": "14",
        "type": "Động từ / Danh từ",
        "ex_cn": "请问，那位先生姓什么？",
        "ex_py": "Qǐngwèn, nà wèi xiānsheng xìng shénme?",
        "ex_vn": "Xin hỏi, vị tiên sinh kia họ gì vậy?"
    },
    {
        "hanzi": "眼睛",
        "pinyin": "yǎnjing",
        "meaning": "mắt, đôi mắt",
        "lesson": "14",
        "type": "Danh từ",
        "ex_cn": "我妹妹的眼睛很大，很漂亮。",
        "ex_py": "Wǒ mèimei de yǎnjing hěn dà, hěn piàoliang.",
        "ex_vn": "Đôi mắt của em gái tôi rất to, rất đẹp."
    },
    {
        "hanzi": "跳舞",
        "pinyin": "tiàowǔ",
        "meaning": "nhảy múa, khiêu vũ",
        "lesson": "14",
        "type": "Động từ",
        "ex_cn": "这个女孩儿从小就喜欢唱歌和跳舞。",
        "ex_py": "Zhège nǚháir cóngxiǎo jiù xǐhuan chànggē hé tiàowǔ.",
        "ex_vn": "Cô bé này từ nhỏ đã thích ca hát và nhảy múa."
    }
]

def main():
    hsk2_path = 'hsk2_vocab_data.json'
    with open(hsk2_path, 'r', encoding='utf-8') as f:
        vocab_data = json.load(f)

    # Filter out old lesson 14 items
    vocab_data = [item for item in vocab_data if str(item.get('lesson')) != '14']

    # Find insertion index (after lesson 13 items)
    insert_idx = 0
    for idx, item in enumerate(vocab_data):
        if str(item.get('lesson')) == '13':
            insert_idx = idx + 1

    # Insert new lesson 14 items
    vocab_data[insert_idx:insert_idx] = lesson14_vocab

    with open(hsk2_path, 'w', encoding='utf-8') as f:
        json.dump(vocab_data, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã cập nhật {hsk2_path} với {len(lesson14_vocab)} từ vựng HSK 2 Bài 14.")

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

    print("🎉 Hoàn tất toàn bộ cập nhật HSK 2 Bài 14!")

if __name__ == '__main__':
    main()
