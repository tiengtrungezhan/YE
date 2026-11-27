import json
import os
import subprocess

# 11 vocabulary items for HSK2 Lesson 15
lesson15_vocab = [
    {
        "hanzi": "姓名",
        "pinyin": "xìngmíng",
        "meaning": "họ tên",
        "lesson": "15",
        "type": "Danh từ",
        "ex_cn": "请在这里写一下你的姓名和电话。",
        "ex_py": "Qǐng zài zhèlǐ xiě yíxià nǐ de xìngmíng hé diànhuà.",
        "ex_vn": "Xin hãy viết họ tên và số điện thoại của bạn ở đây một chút."
    },
    {
        "hanzi": "出国",
        "pinyin": "chūguó",
        "meaning": "ra nước ngoài, xuất ngoại",
        "lesson": "15",
        "type": "Động từ",
        "ex_cn": "我哥哥明年要出国上大学了。",
        "ex_py": "Wǒ gēge míngnián yào chūguó shàng dàxué le.",
        "ex_vn": "Sang năm anh trai tôi sắp ra nước ngoài học đại học rồi."
    },
    {
        "hanzi": "门票",
        "pinyin": "ménpiào",
        "meaning": "vé vào cửa",
        "lesson": "15",
        "type": "Danh từ",
        "ex_cn": "我们去旅游时，我先在网上买了门票。",
        "ex_py": "Wǒmen qù lǚyóu shí, wǒ xiān zài wǎngshang mǎi le ménpiào.",
        "ex_vn": "Lúc chúng tôi đi du lịch, tôi đã mua vé vào cửa trên mạng trước."
    },
    {
        "hanzi": "高中",
        "pinyin": "gāozhōng",
        "meaning": "cấp 3, trung học phổ thông",
        "lesson": "15",
        "type": "Danh từ",
        "ex_cn": "妹妹今年上高中了，她每天都很忙。",
        "ex_py": "Mèimei jīnnián shàng gāozhōng le, tā měitiān dōu hěn máng.",
        "ex_vn": "Em gái năm nay lên cấp 3 rồi, ngày nào em ấy cũng rất bận."
    },
    {
        "hanzi": "出门",
        "pinyin": "chūmén",
        "meaning": "ra khỏi nhà, ra ngoài",
        "lesson": "15",
        "type": "Động từ",
        "ex_cn": "外面很冷，你出门时多穿一件衣服吧。",
        "ex_py": "Wàimian hěn lěng, nǐ chūmén shí duō chuān yí jiàn yīfu ba.",
        "ex_vn": "Bên ngoài rất lạnh, lúc ra khỏi nhà bạn mặc thêm một chiếc áo nhé."
    },
    {
        "hanzi": "路",
        "pinyin": "lù",
        "meaning": "đường, con đường",
        "lesson": "15",
        "type": "Danh từ",
        "ex_cn": "请问，去火车站的路怎么走？",
        "ex_py": "Qǐngwèn, qù huǒchēzhàn de lù zěnme zǒu?",
        "ex_vn": "Xin hỏi, đường đi ga tàu hỏa đi như thế nào ạ?"
    },
    {
        "hanzi": "机场",
        "pinyin": "jīchǎng",
        "meaning": "sân bay",
        "lesson": "15",
        "type": "Danh từ",
        "ex_cn": "我坐地铁去机场接我的朋友。",
        "ex_py": "Wǒ zuò dìtiě qù jīchǎng jiē wǒ de péngyou.",
        "ex_vn": "Tôi đi tàu điện ngầm ra sân bay đón bạn của tôi."
    },
    {
        "hanzi": "机票",
        "pinyin": "jīpiào",
        "meaning": "vé máy bay",
        "lesson": "15",
        "type": "Danh từ",
        "ex_cn": "我已经买好去北京的机票了。",
        "ex_py": "Wǒ yǐjīng mǎi hǎo qù Běijīng de jīpiào le.",
        "ex_vn": "Tôi đã mua xong vé máy bay đi Bắc Kinh rồi."
    },
    {
        "hanzi": "飞",
        "pinyin": "fēi",
        "meaning": "bay",
        "lesson": "15",
        "type": "Động từ",
        "ex_cn": "一只小鸟从房子前面飞过去了。",
        "ex_py": "Yì zhī xiǎo niǎo cóng fángzi qiánmian fēi guòqù le.",
        "ex_vn": "Một chú chim nhỏ bay vụt qua phía trước ngôi nhà."
    },
    {
        "hanzi": "好像",
        "pinyin": "hǎoxiàng",
        "meaning": "dường như, hình như, giống như",
        "lesson": "15",
        "type": "Phó từ / Động từ",
        "ex_cn": "天那么阴，好像快要下雨了。",
        "ex_py": "Tiān nàme yīn, hǎoxiàng kuàiyào xiàyǔ le.",
        "ex_vn": "Trời âm u như thế, hình như sắp mưa rồi."
    },
    {
        "hanzi": "鸟",
        "pinyin": "niǎo",
        "meaning": "chim, con chim",
        "lesson": "15",
        "type": "Danh từ",
        "ex_cn": "你听，外面的小鸟正在唱歌呢！",
        "ex_py": "Nǐ tīng, wàimian de xiǎo niǎo zhèngzài chànggē ne!",
        "ex_vn": "Bạn nghe kìa, chú chim nhỏ bên ngoài đang hót đấy!"
    }
]

def main():
    hsk2_path = 'hsk2_vocab_data.json'
    with open(hsk2_path, 'r', encoding='utf-8') as f:
        vocab_data = json.load(f)

    # Filter out old lesson 15 items
    vocab_data = [item for item in vocab_data if str(item.get('lesson')) != '15']

    # Find insertion index (after lesson 14 items)
    insert_idx = 0
    for idx, item in enumerate(vocab_data):
        if str(item.get('lesson')) == '14':
            insert_idx = idx + 1

    # Insert new lesson 15 items
    vocab_data[insert_idx:insert_idx] = lesson15_vocab

    with open(hsk2_path, 'w', encoding='utf-8') as f:
        json.dump(vocab_data, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã cập nhật {hsk2_path} với {len(lesson15_vocab)} từ vựng HSK 2 Bài 15.")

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

    print("🎉 Hoàn tất toàn bộ cập nhật HSK 2 Bài 15!")

if __name__ == '__main__':
    main()
