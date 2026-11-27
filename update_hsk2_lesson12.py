import json
import os
import subprocess

# 11 vocabulary items for HSK2 Lesson 12
lesson12_vocab = [
    {
        "hanzi": "事情",
        "pinyin": "shìqing",
        "meaning": "việc, sự việc",
        "lesson": "12",
        "type": "Danh từ",
        "ex_cn": "我今天有很多事情要做，不能出去玩了。",
        "ex_py": "Wǒ jīntiān yǒu hěn duō shìqing yào zuò, bù néng chūqù wán le.",
        "ex_vn": "Hôm nay tôi có rất nhiều việc phải làm, không thể ra ngoài chơi được rồi."
    },
    {
        "hanzi": "晴",
        "pinyin": "qíng",
        "meaning": "nắng, quang đãng, trời nắng",
        "lesson": "12",
        "type": "Tính từ",
        "ex_cn": "今天天晴了，我们一起去踢足球吧。",
        "ex_py": "Jīntiān tiān qíng le, wǒmen yìqǐ qù tī zúqiú ba.",
        "ex_vn": "Hôm nay trời nắng rồi, chúng ta cùng đi đá bóng đi."
    },
    {
        "hanzi": "正",
        "pinyin": "zhèng",
        "meaning": "đang, đúng lúc",
        "lesson": "12",
        "type": "Phó từ",
        "ex_cn": "我正准备去饭馆吃饭呢，你就来了。",
        "ex_py": "Wǒ zhèng zhǔnbèi qù fànguǎn chīfàn ne, nǐ jiù lái le.",
        "ex_vn": "Tôi đang chuẩn bị đi nhà hàng ăn cơm thì bạn liền tới rồi."
    },
    {
        "hanzi": "外面",
        "pinyin": "wàimian",
        "meaning": "bên ngoài, ở ngoài",
        "lesson": "12",
        "type": "Phương vị từ",
        "ex_cn": "外面正在下雪，我们不要出去了。",
        "ex_py": "Wàimian zhèngzài xiàxuě, wǒmen bú yào chūqù le.",
        "ex_vn": "Bên ngoài đang có tuyết rơi, chúng ta đừng ra ngoài nữa."
    },
    {
        "hanzi": "阴",
        "pinyin": "yīn",
        "meaning": "âm u, râm, nhiều mây",
        "lesson": "12",
        "type": "Tính từ",
        "ex_cn": "今天天气有点儿阴，快要下雨了。",
        "ex_py": "Jīntiān tiānqì yǒudiǎnr yīn, kuàiyào xiàyǔ le.",
        "ex_vn": "Thời tiết hôm nay hơi âm u, sắp mưa rồi."
    },
    {
        "hanzi": "从小",
        "pinyin": "cóngxiǎo",
        "meaning": "từ nhỏ, từ bé",
        "lesson": "12",
        "type": "Phó từ",
        "ex_cn": "我从小就非常喜欢游泳和跑步。",
        "ex_py": "Wǒ cóngxiǎo jiù fēicháng xǐhuan yóuyǒng hé pǎobù.",
        "ex_vn": "Từ nhỏ tôi đã vô cùng thích bơi lội và chạy bộ."
    },
    {
        "hanzi": "地铁",
        "pinyin": "dìtiě",
        "meaning": "tàu điện ngầm",
        "lesson": "12",
        "type": "Danh từ",
        "ex_cn": "我每天坐地铁去公司上班。",
        "ex_py": "Wǒ měitiān zuò dìtiě qù gōngsī shàngbān.",
        "ex_vn": "Ngày nào tôi cũng đi tàu điện ngầm đến công ty làm việc."
    },
    {
        "hanzi": "楼",
        "pinyin": "lóu",
        "meaning": "tòa nhà, tầng, lầu",
        "lesson": "12",
        "type": "Danh từ",
        "ex_cn": "这个楼旁边是一个很大的商场。",
        "ex_py": "Zhège lóu pángbiān shì yí gè hěn dà de shāngchǎng.",
        "ex_vn": "Bên cạnh tòa nhà này là một trung tâm thương mại rất lớn."
    },
    {
        "hanzi": "站",
        "pinyin": "zhàn",
        "meaning": "trạm, ga, bến; đứng",
        "lesson": "12",
        "type": "Danh từ / Động từ",
        "ex_cn": "地铁站离我家很近，走路五分钟就到了。",
        "ex_py": "Dìtiězhàn lí wǒ jiā hěn jìn, zǒulù wǔ fēnzhōng jiù dào le.",
        "ex_vn": "Ga tàu điện ngầm cách nhà tôi rất gần, đi bộ 5 phút là tới rồi."
    },
    {
        "hanzi": "小时候",
        "pinyin": "xiǎoshíhou",
        "meaning": "lúc nhỏ, hồi nhỏ",
        "lesson": "12",
        "type": "Danh từ",
        "ex_cn": "小时候，我经常和哥哥一起去踢球。",
        "ex_py": "Xiǎoshíhou, wǒ jīngcháng hé gēge yìqǐ qù tī qiú.",
        "ex_vn": "Hồi nhỏ, tôi thường xuyên cùng anh trai đi đá bóng."
    },
    {
        "hanzi": "好",
        "pinyin": "hǎo",
        "meaning": "thật, rất, quá (biểu thị mức độ cao)",
        "lesson": "12",
        "type": "Phó từ",
        "ex_cn": "这里的风景好漂亮啊。",
        "ex_py": "Zhèlǐ de fēngjǐng hǎo piàoliang a.",
        "ex_vn": "Phong cảnh ở đây đẹp quá đi mất!"
    }
]

def main():
    hsk2_path = 'hsk2_vocab_data.json'
    with open(hsk2_path, 'r', encoding='utf-8') as f:
        vocab_data = json.load(f)

    # Filter out old lesson 12 items
    vocab_data = [item for item in vocab_data if str(item.get('lesson')) != '12']

    # Find insertion index (after lesson 11 items)
    insert_idx = 0
    for idx, item in enumerate(vocab_data):
        if str(item.get('lesson')) == '11':
            insert_idx = idx + 1

    # Insert new lesson 12 items
    vocab_data[insert_idx:insert_idx] = lesson12_vocab

    with open(hsk2_path, 'w', encoding='utf-8') as f:
        json.dump(vocab_data, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã cập nhật {hsk2_path} với {len(lesson12_vocab)} từ vựng HSK 2 Bài 12.")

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

    print("🎉 Hoàn tất toàn bộ cập nhật HSK 2 Bài 12!")

if __name__ == '__main__':
    main()
