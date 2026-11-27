import json
import os
import subprocess

# 13 vocabulary items for HSK2 Lesson 13
lesson13_vocab = [
    {
        "hanzi": "新年",
        "pinyin": "xīnnián",
        "meaning": "năm mới, Tết",
        "lesson": "13",
        "type": "Danh từ",
        "ex_cn": "快要过新年了，我给爸爸妈妈准备了礼物。",
        "ex_py": "Kuàiyào guò xīnnián le, wǒ gěi bàba māma zhǔnbèi le lǐwù.",
        "ex_vn": "Sắp đón năm mới rồi, tôi đã chuẩn bị quà cho bố mẹ."
    },
    {
        "hanzi": "教",
        "pinyin": "jiāo",
        "meaning": "dạy",
        "lesson": "13",
        "type": "Động từ",
        "ex_cn": "中文老师教我们写汉字，她教得很好。",
        "ex_py": "Zhōngwén lǎoshī jiāo wǒmen xiě Hànzì, tā jiāo de hěn hǎo.",
        "ex_vn": "Cô giáo tiếng Trung dạy chúng tôi viết chữ Hán, cô ấy dạy rất giỏi."
    },
    {
        "hanzi": "花",
        "pinyin": "huā",
        "meaning": "hoa, bông hoa",
        "lesson": "13",
        "type": "Danh từ",
        "ex_cn": "弟弟给妈妈买了一些花。",
        "ex_py": "Dìdi gěi māma mǎi le yìxiē huā.",
        "ex_vn": "Em trai mua một ít hoa tặng mẹ."
    },
    {
        "hanzi": "希望",
        "pinyin": "xīwàng",
        "meaning": "hy vọng, mong muốn",
        "lesson": "13",
        "type": "Động từ / Danh từ",
        "ex_cn": "我希望明年能去中国旅游。",
        "ex_py": "Wǒ xīwàng míngnián néng qù Zhōngguó lǚyóu.",
        "ex_vn": "Tôi hy vọng năm sau có thể đi Trung Quốc du lịch."
    },
    {
        "hanzi": "上面",
        "pinyin": "shàngmian",
        "meaning": "bên trên, phía trên",
        "lesson": "13",
        "type": "Phương vị từ",
        "ex_cn": "桌子上面有我的手表和书包。",
        "ex_py": "Zhuōzi shàngmian yǒu wǒ de shǒubiǎo hé shūbāo.",
        "ex_vn": "Bên trên bàn có đồng hồ đeo tay và cặp sách của tôi."
    },
    {
        "hanzi": "洗手间",
        "pinyin": "xǐshǒujiān",
        "meaning": "nhà vệ sinh",
        "lesson": "13",
        "type": "Danh từ",
        "ex_cn": "请问，洗手间在饭馆的左边还是右边？",
        "ex_py": "Qǐngwèn, xǐshǒujiān zài fànguǎn de zuǒbian háishi yòubian?",
        "ex_vn": "Xin hỏi, nhà vệ sinh ở bên trái hay bên phải nhà hàng vậy?"
    },
    {
        "hanzi": "里面",
        "pinyin": "lǐmian",
        "meaning": "bên trong, phía trong",
        "lesson": "13",
        "type": "Phương vị từ",
        "ex_cn": "书包里面有很多本子和笔。",
        "ex_py": "Shūbāo lǐmian yǒu hěn duō běnzi hé bǐ.",
        "ex_vn": "Bên trong cặp sách có rất nhiều vở và bút."
    },
    {
        "hanzi": "笔",
        "pinyin": "bǐ",
        "meaning": "bút",
        "lesson": "13",
        "type": "Danh từ",
        "ex_cn": "妈妈给我买了很多漂亮的笔。",
        "ex_py": "Māma gěi wǒ mǎi le hěn duō piàoliang de bǐ.",
        "ex_vn": "Mẹ mua cho tôi rất nhiều bút đẹp."
    },
    {
        "hanzi": "可能",
        "pinyin": "kěnéng",
        "meaning": "có thể, có lẽ",
        "lesson": "13",
        "type": "Phó từ / Động từ",
        "ex_cn": "天那么阴，下午可能会下雨。",
        "ex_py": "Tiān nàme yīn, xiàwǔ kěnéng huì xiàyǔ.",
        "ex_vn": "Trời âm u như thế, buổi chiều có lẽ sẽ mưa."
    },
    {
        "hanzi": "上网",
        "pinyin": "shàngwǎng",
        "meaning": "lên mạng, truy cập mạng",
        "lesson": "13",
        "type": "Động từ",
        "ex_cn": "我晚上经常上网看电影。",
        "ex_py": "Wǒ wǎnshang jīngcháng shàngwǎng kàn diànyǐng.",
        "ex_vn": "Buổi tối tôi thường xuyên lên mạng xem phim."
    },
    {
        "hanzi": "那样",
        "pinyin": "nàyàng",
        "meaning": "như thế, như vậy",
        "lesson": "13",
        "type": "Đại từ",
        "ex_cn": "不要那样做，对身体不好。",
        "ex_py": "Bú yào nàyàng zuò, duì shēntǐ bù hǎo.",
        "ex_vn": "Đừng làm như vậy, không tốt cho sức khỏe đâu."
    },
    {
        "hanzi": "告诉",
        "pinyin": "gàosu",
        "meaning": "nói cho biết, bảo",
        "lesson": "13",
        "type": "Động từ",
        "ex_cn": "明天去不去游泳，请你告诉我。",
        "ex_py": "Míngtiān qù bu qù yóuyǒng, qǐng nǐ gàosu wǒ.",
        "ex_vn": "Ngày mai có đi bơi hay không, xin bạn hãy nói cho tôi biết."
    },
    {
        "hanzi": "班",
        "pinyin": "bān",
        "meaning": "lớp, lớp học",
        "lesson": "13",
        "type": "Danh từ",
        "ex_cn": "我们班今天有六位同学请假。",
        "ex_py": "Wǒmen bān jīntiān yǒu liù wèi tóngxué qǐngjià.",
        "ex_vn": "Lớp chúng tôi hôm nay có sáu bạn học sinh xin nghỉ phép."
    }
]

def main():
    hsk2_path = 'hsk2_vocab_data.json'
    with open(hsk2_path, 'r', encoding='utf-8') as f:
        vocab_data = json.load(f)

    # Filter out old lesson 13 items
    vocab_data = [item for item in vocab_data if str(item.get('lesson')) != '13']

    # Find insertion index (after lesson 12 items)
    insert_idx = 0
    for idx, item in enumerate(vocab_data):
        if str(item.get('lesson')) == '12':
            insert_idx = idx + 1

    # Insert new lesson 13 items
    vocab_data[insert_idx:insert_idx] = lesson13_vocab

    with open(hsk2_path, 'w', encoding='utf-8') as f:
        json.dump(vocab_data, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã cập nhật {hsk2_path} với {len(lesson13_vocab)} từ vựng HSK 2 Bài 13.")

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

    print("🎉 Hoàn tất toàn bộ cập nhật HSK 2 Bài 13!")

if __name__ == '__main__':
    main()
