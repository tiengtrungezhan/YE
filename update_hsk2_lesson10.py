import json
import os
import subprocess

# 14 vocabulary items for HSK2 Lesson 10
lesson10_vocab = [
    {
        "hanzi": "开学",
        "pinyin": "kāixué",
        "meaning": "khai giảng, tựu trường",
        "lesson": "10",
        "type": "Động từ",
        "ex_cn": "明天就要开学了，我准备好了书包和本子。",
        "ex_py": "Míngtiān jiùyào kāixué le, wǒ zhǔnbèi hǎo le shūbāo hé běnzi.",
        "ex_vn": "Ngày mai sắp khai giảng rồi, tôi đã chuẩn bị xong cặp sách và vở."
    },
    {
        "hanzi": "门",
        "pinyin": "mén",
        "meaning": "cửa",
        "lesson": "10",
        "type": "Danh từ",
        "ex_cn": "天气有点儿热，请打开门吧。",
        "ex_py": "Tiānqì yǒudiǎnr rè, qǐng dǎkāi mén ba.",
        "ex_vn": "Thời tiết hơi nóng một chút, xin hãy mở cửa ra đi."
    },
    {
        "hanzi": "后面",
        "pinyin": "hòumian",
        "meaning": "phía sau, đằng sau",
        "lesson": "10",
        "type": "Phương vị từ",
        "ex_cn": "那个男孩儿坐在我的后面。",
        "ex_py": "Nàge nánháir zuò zài wǒ de hòumian.",
        "ex_vn": "Cậu bé kia ngồi ở phía sau tôi."
    },
    {
        "hanzi": "笔",
        "pinyin": "bǐ",
        "meaning": "bút",
        "lesson": "10",
        "type": "Danh từ",
        "ex_cn": "我的笔坏了，我要去商店买新笔。",
        "ex_py": "Wǒ de bǐ huài le, wǒ yào qù shāngdiàn mǎi xīn bǐ.",
        "ex_vn": "Bút của tôi hỏng rồi, tôi phải đi cửa hàng mua bút mới."
    },
    {
        "hanzi": "帮",
        "pinyin": "bāng",
        "meaning": "giúp, giúp đỡ",
        "lesson": "10",
        "type": "Động từ",
        "ex_cn": "你能帮我买一杯咖啡吗？",
        "ex_py": "Nǐ néng bāng wǒ mǎi yì bēi kāfēi ma?",
        "ex_vn": "Bạn có thể giúp tôi mua một ly cà phê không?"
    },
    {
        "hanzi": "考试",
        "pinyin": "kǎoshì",
        "meaning": "thi, kỳ thi",
        "lesson": "10",
        "type": "Danh từ / Động từ",
        "ex_cn": "下个周有汉语考试，我每天都在学习。",
        "ex_py": "Xià gè zhōu yǒu Hànyǔ kǎoshì, wǒ měitiān dōu zài xuéxí.",
        "ex_vn": "Tuần sau có kỳ thi tiếng Hán, ngày nào tôi cũng đang học."
    },
    {
        "hanzi": "词",
        "pinyin": "cí",
        "meaning": "từ, từ ngữ",
        "lesson": "10",
        "type": "Danh từ",
        "ex_cn": "这个中文词是什么意思，你懂吗？",
        "ex_py": "Zhège Zhōngwén cí shì shénme yìsi, nǐ dǒng ma?",
        "ex_vn": "Từ tiếng Trung này có nghĩa là gì, bạn hiểu không?"
    },
    {
        "hanzi": "本子",
        "pinyin": "běnzi",
        "meaning": "quyển vở, sổ tay",
        "lesson": "10",
        "type": "Danh từ",
        "ex_cn": "桌子上有一个黑色的本子。",
        "ex_py": "Zhuōzi shàng yǒu yí gè hēisè de běnzi.",
        "ex_vn": "Trên bàn có một quyển vở màu đen."
    },
    {
        "hanzi": "错",
        "pinyin": "cuò",
        "meaning": "sai, nhầm",
        "lesson": "10",
        "type": "Tính từ / Động từ",
        "ex_cn": "不好意思，这个汉字我写错了。",
        "ex_py": "Bù hǎoyìsi, zhège Hànzì wǒ xiě cuò le.",
        "ex_vn": "Ngại quá, chữ Hán này tôi viết sai rồi."
    },
    {
        "hanzi": "题",
        "pinyin": "tí",
        "meaning": "câu hỏi, đề bài",
        "lesson": "10",
        "type": "Danh từ",
        "ex_cn": "今天的考试题很多，我没做完。",
        "ex_py": "Jīntiān de kǎoshì tí hěn duō, wǒ méi zuò wán.",
        "ex_vn": "Đề thi hôm nay rất nhiều, tôi chưa làm xong."
    },
    {
        "hanzi": "还是",
        "pinyin": "háishi",
        "meaning": "hay là (lựa chọn); vẫn",
        "lesson": "10",
        "type": "Liên từ / Phó từ",
        "ex_cn": "我们是坐公交车去，还是走路去？",
        "ex_py": "Wǒmen shì zuò gōngjiāochē qù, háishi zǒulù qù?",
        "ex_vn": "Chúng ta đi bằng xe buýt hay là đi bộ?"
    },
    {
        "hanzi": "考",
        "pinyin": "kǎo",
        "meaning": "thi, kiểm tra",
        "lesson": "10",
        "type": "Động từ",
        "ex_cn": "昨天的汉语考试你考得怎么样？",
        "ex_py": "Zuótiān de Hànyǔ kǎoshì nǐ kǎo de zěnmeyàng?",
        "ex_vn": "Kỳ thi tiếng Hán hôm qua bạn thi thế nào?"
    },
    {
        "hanzi": "快要",
        "pinyin": "kuàiyào",
        "meaning": "sắp, sắp sửa",
        "lesson": "10",
        "type": "Phó từ",
        "ex_cn": "快要考试了，我们一起去书店买书吧。",
        "ex_py": "Kuàiyào kǎoshì le, wǒmen yìqǐ qù shūdiàn mǎi shū ba.",
        "ex_vn": "Sắp thi rồi, chúng ta cùng đi hiệu sách mua sách đi."
    },
    {
        "hanzi": "笑",
        "pinyin": "xiào",
        "meaning": "cười",
        "lesson": "10",
        "type": "Động từ",
        "ex_cn": "小男孩儿看见那个礼物，高兴地笑了。",
        "ex_py": "Xiǎo nánháir kànjiàn nàge lǐwù, gāoxìng de xiào le.",
        "ex_vn": "Cậu bé nhìn thấy món quà đó, vui vẻ cười lên."
    }
]

def main():
    hsk2_path = 'hsk2_vocab_data.json'
    with open(hsk2_path, 'r', encoding='utf-8') as f:
        vocab_data = json.load(f)

    # Filter out old lesson 10 items
    vocab_data = [item for item in vocab_data if str(item.get('lesson')) != '10']

    # Find insertion index (after lesson 9 items)
    insert_idx = 0
    for idx, item in enumerate(vocab_data):
        if str(item.get('lesson')) == '9':
            insert_idx = idx + 1

    # Insert new lesson 10 items
    vocab_data[insert_idx:insert_idx] = lesson10_vocab

    with open(hsk2_path, 'w', encoding='utf-8') as f:
        json.dump(vocab_data, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã cập nhật {hsk2_path} với {len(lesson10_vocab)} từ vựng HSK 2 Bài 10.")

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

    print("🎉 Hoàn tất toàn bộ cập nhật HSK 2 Bài 10!")

if __name__ == '__main__':
    main()
