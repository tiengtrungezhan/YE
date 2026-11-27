import json
import os
import subprocess

# 15 vocabulary items for HSK2 Lesson 7
lesson7_vocab = [
    {
        "hanzi": "从",
        "pinyin": "cóng",
        "meaning": "từ (thời gian, địa điểm, xuất phát điểm)",
        "lesson": "7",
        "type": "Giới từ",
        "ex_cn": "从上小学开始，我每天都跟爸爸去公园打球。",
        "ex_py": "Cóng shàng xiǎoxué kāishǐ, wǒ měitiān dōu gēn bàba qù gōngyuán dǎ qiú.",
        "ex_vn": "Từ khi bắt đầu học tiểu học, ngày nào tôi cũng cùng bố đi công viên đánh bóng."
    },
    {
        "hanzi": "往",
        "pinyin": "wǎng",
        "meaning": "về phía, hướng về",
        "lesson": "7",
        "type": "Giới từ",
        "ex_cn": "你怎么一下课就往外跑？",
        "ex_py": "Nǐ zěnme yí xiàkè jiù wǎng wài pǎo?",
        "ex_vn": "Sao bạn vừa tan học đã chạy ra ngoài thế?"
    },
    {
        "hanzi": "跑",
        "pinyin": "pǎo",
        "meaning": "chạy",
        "lesson": "7",
        "type": "Động từ",
        "ex_cn": "我跑得不快，也不太喜欢跑步。",
        "ex_py": "Wǒ pǎo de bú kuài, yě bú tài xǐhuan pǎobù.",
        "ex_vn": "Tôi chạy không nhanh, cũng không thích chạy bộ lắm."
    },
    {
        "hanzi": "打",
        "pinyin": "dǎ",
        "meaning": "đánh, chơi (các môn thể thao dùng tay)",
        "lesson": "7",
        "type": "Động từ",
        "ex_cn": "我跟同学约好了，一起去打篮球。",
        "ex_py": "Wǒ gēn tóngxué yuēhǎo le, yìqǐ qù dǎ lánqiú.",
        "ex_vn": "Tôi hẹn với bạn học rồi, cùng đi chơi bóng rổ."
    },
    {
        "hanzi": "篮球",
        "pinyin": "lánqiú",
        "meaning": "bóng rổ",
        "lesson": "7",
        "type": "Danh từ",
        "ex_cn": "你是不是很喜欢打篮球？",
        "ex_py": "Nǐ shì bú shì hěn xǐhuan dǎ lánqiú?",
        "ex_vn": "Có phải bạn rất thích chơi bóng rổ không?"
    },
    {
        "hanzi": "运动",
        "pinyin": "yùndòng",
        "meaning": "vận động, tập thể thao",
        "lesson": "7",
        "type": "Động từ / Danh từ",
        "ex_cn": "我爸爸特别爱运动。",
        "ex_py": "Wǒ bàba tèbié ài yùndòng.",
        "ex_vn": "Bố tôi đặc biệt thích vận động."
    },
    {
        "hanzi": "踢",
        "pinyin": "tī",
        "meaning": "đá",
        "lesson": "7",
        "type": "Động từ",
        "ex_cn": "我还喜欢踢足球。",
        "ex_py": "Wǒ hái xǐhuan tī zúqiú.",
        "ex_vn": "Tôi còn thích đá bóng."
    },
    {
        "hanzi": "足球",
        "pinyin": "zúqiú",
        "meaning": "bóng đá",
        "lesson": "7",
        "type": "Danh từ",
        "ex_cn": "一到星期天就跟朋友们去踢球。",
        "ex_py": "Yí dào xīngqītiān jiù gēn péngyoumen qù tī qiú.",
        "ex_vn": "Hễ đến Chủ nhật là đi đá bóng với bạn bè."
    },
    {
        "hanzi": "球",
        "pinyin": "qiú",
        "meaning": "bóng, quả bóng",
        "lesson": "7",
        "type": "Danh từ",
        "ex_cn": "我喜欢打篮球。",
        "ex_py": "Wǒ xǐhuan dǎ lánqiú.",
        "ex_vn": "Tôi thích chơi bóng rổ."
    },
    {
        "hanzi": "得",
        "pinyin": "de",
        "meaning": "(trợ từ đứng sau động từ/tính từ nối với bổ ngữ)",
        "lesson": "7",
        "type": "Trợ từ",
        "ex_cn": "我踢得还可以。",
        "ex_py": "Wǒ tī de hái kěyǐ.",
        "ex_vn": "Tôi đá cũng tạm được."
    },
    {
        "hanzi": "跑步",
        "pinyin": "pǎobù",
        "meaning": "chạy bộ",
        "lesson": "7",
        "type": "Động từ",
        "ex_cn": "我每周末都跑步。",
        "ex_py": "Wǒ měi zhōumò dōu pǎobù.",
        "ex_vn": "Cuối tuần nào tôi cũng chạy bộ."
    },
    {
        "hanzi": "游泳",
        "pinyin": "yóuyǒng",
        "meaning": "bơi, bơi lội",
        "lesson": "7",
        "type": "Động từ",
        "ex_cn": "我不会游泳。",
        "ex_py": "Wǒ bú huì yóuyǒng.",
        "ex_vn": "Tôi không biết bơi."
    },
    {
        "hanzi": "游",
        "pinyin": "yóu",
        "meaning": "bơi",
        "lesson": "7",
        "type": "Động từ",
        "ex_cn": "我游泳游得不快。",
        "ex_py": "Wǒ yóuyǒng yóu de bú kuài.",
        "ex_vn": "Tôi bơi không nhanh."
    },
    {
        "hanzi": "爱好",
        "pinyin": "àihào",
        "meaning": "sở thích; thích",
        "lesson": "7",
        "type": "Danh từ / Động từ",
        "ex_cn": "我的爱好是旅游。",
        "ex_py": "Wǒ de àihào shì lǚyóu.",
        "ex_vn": "Sở thích của tôi là du lịch."
    },
    {
        "hanzi": "开始",
        "pinyin": "kāishǐ",
        "meaning": "bắt đầu",
        "lesson": "7",
        "type": "Động từ",
        "ex_cn": "我从八岁开始学中文。",
        "ex_py": "Wǒ cóng bā suì kāishǐ xué Zhōngwén.",
        "ex_vn": "Tôi bắt đầu học tiếng Trung từ năm 8 tuổi."
    }
]

def main():
    hsk2_path = 'hsk2_vocab_data.json'
    with open(hsk2_path, 'r', encoding='utf-8') as f:
        vocab_data = json.load(f)

    # Filter out old lesson 7 items
    vocab_data = [item for item in vocab_data if str(item.get('lesson')) != '7']

    # Find insertion index (after lesson 6 items)
    insert_idx = 0
    for idx, item in enumerate(vocab_data):
        if str(item.get('lesson')) == '6':
            insert_idx = idx + 1

    # Insert new lesson 7 items
    vocab_data[insert_idx:insert_idx] = lesson7_vocab

    with open(hsk2_path, 'w', encoding='utf-8') as f:
        json.dump(vocab_data, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã cập nhật {hsk2_path} với {len(lesson7_vocab)} từ vựng HSK 2 Bài 7.")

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

    print("🎉 Hoàn tất toàn bộ cập nhật HSK 2 Bài 7!")

if __name__ == '__main__':
    main()
