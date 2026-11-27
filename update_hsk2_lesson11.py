import json
import os
import subprocess

# 13 vocabulary items for HSK2 Lesson 11
lesson11_vocab = [
    {
        "hanzi": "头",
        "pinyin": "tóu",
        "meaning": "đầu",
        "lesson": "11",
        "type": "Danh từ",
        "ex_cn": "我有点儿头疼，今天不想去上班了。",
        "ex_py": "Wǒ yǒudiǎnr tóuténg, jīntiān bù xiǎng qù shàngbān le.",
        "ex_vn": "Tôi hơi đau đầu, hôm nay không muốn đi làm nữa."
    },
    {
        "hanzi": "疼",
        "pinyin": "téng",
        "meaning": "đau",
        "lesson": "11",
        "type": "Tính từ / Động từ",
        "ex_cn": "我昨天晚上没睡好，今天头很疼。",
        "ex_py": "Wǒ zuótiān wǎnshang méi shuì hǎo, jīntiān tóu hěn téng.",
        "ex_vn": "Tối qua tôi ngủ không ngon, hôm nay đầu rất đau."
    },
    {
        "hanzi": "经常",
        "pinyin": "jīngcháng",
        "meaning": "thường xuyên",
        "lesson": "11",
        "type": "Phó từ",
        "ex_cn": "我经常和朋友一起去运动。",
        "ex_py": "Wǒ jīngcháng hé péngyou yìqǐ qù yùndòng.",
        "ex_vn": "Tôi thường xuyên cùng bạn đi tập thể thao."
    },
    {
        "hanzi": "动",
        "pinyin": "dòng",
        "meaning": "động, cử động, di chuyển",
        "lesson": "11",
        "type": "Động từ",
        "ex_cn": "我的手有点儿疼，不能动。",
        "ex_py": "Wǒ de shǒu yǒudiǎnr téng, bù néng dòng.",
        "ex_vn": "Tay của tôi hơi đau, không cử động được."
    },
    {
        "hanzi": "着",
        "pinyin": "zhe",
        "meaning": "(trợ từ biểu thị trạng thái đang tiếp diễn)",
        "lesson": "11",
        "type": "Trợ từ",
        "ex_cn": "他在门口笑着等我们。",
        "ex_py": "Tā zài ménkǒu xiào zhe děng wǒmen.",
        "ex_vn": "Anh ấy đang cười đợi chúng tôi ở cổng."
    },
    {
        "hanzi": "路上",
        "pinyin": "lùshang",
        "meaning": "trên đường",
        "lesson": "11",
        "type": "Danh từ",
        "ex_cn": "我去医院的路上看见了一个药店。",
        "ex_py": "Wǒ qù yīyuàn de lùshang kànjiàn le yí gè yàodiàn.",
        "ex_vn": "Trên đường đi bệnh viện tôi nhìn thấy một hiệu thuốc."
    },
    {
        "hanzi": "慢",
        "pinyin": "màn",
        "meaning": "chậm",
        "lesson": "11",
        "type": "Tính từ",
        "ex_cn": "路上车太多了，公交车开得很慢。",
        "ex_py": "Lùshang chē tài duō le, gōngjiāochē kāi de hěn màn.",
        "ex_vn": "Trên đường nhiều xe quá, xe buýt chạy rất chậm."
    },
    {
        "hanzi": "进",
        "pinyin": "jìn",
        "meaning": "vào, đi vào",
        "lesson": "11",
        "type": "Động từ",
        "ex_cn": "外边那么冷，快进房间喝杯茶吧。",
        "ex_py": "Wàibian nàme lěng, kuài jìn fángjiān hē bēi chá ba.",
        "ex_vn": "Bên ngoài lạnh như thế, mau vào phòng uống tách trà đi."
    },
    {
        "hanzi": "药",
        "pinyin": "yào",
        "meaning": "thuốc",
        "lesson": "11",
        "type": "Danh từ",
        "ex_cn": "医生让我每天吃三次药，多喝水。",
        "ex_py": "Yīshēng ràng wǒ měitiān chī sān cì yào, duō hē shuǐ.",
        "ex_vn": "Bác sĩ bảo tôi mỗi ngày uống thuốc ba lần, uống nhiều nước."
    },
    {
        "hanzi": "身体",
        "pinyin": "shēntǐ",
        "meaning": "cơ thể, sức khỏe",
        "lesson": "11",
        "type": "Danh từ",
        "ex_cn": "经常运动对身体很好。",
        "ex_py": "Jīngcháng yùndòng duì shēntǐ hěn hǎo.",
        "ex_vn": "Thường xuyên vận động rất tốt cho sức khỏe."
    },
    {
        "hanzi": "时",
        "pinyin": "shí",
        "meaning": "lúc, khi",
        "lesson": "11",
        "type": "Danh từ",
        "ex_cn": "我生病时，妈妈经常帮我做饭。",
        "ex_py": "Wǒ shēngbìng shí, māma jīngcháng bāng wǒ zuòfàn.",
        "ex_vn": "Lúc tôi bị ốm, mẹ thường xuyên giúp tôi nấu cơm."
    },
    {
        "hanzi": "最",
        "pinyin": "zuì",
        "meaning": "nhất",
        "lesson": "11",
        "type": "Phó từ",
        "ex_cn": "我最喜欢吃的菜是北京烤鸭。",
        "ex_py": "Wǒ zuì xǐhuan chī de cài shì Běijīng kǎoyā.",
        "ex_vn": "Món ăn tôi thích ăn nhất là vịt quay Bắc Kinh."
    },
    {
        "hanzi": "药店",
        "pinyin": "yàodiàn",
        "meaning": "hiệu thuốc, nhà thuốc",
        "lesson": "11",
        "type": "Danh từ",
        "ex_cn": "医院旁边有一个大药店，我进去买药。",
        "ex_py": "Yīyuàn pángbiān yǒu yí gè dà yàodiàn, wǒ jìnqù mǎi yào.",
        "ex_vn": "Bên cạnh bệnh viện có một hiệu thuốc lớn, tôi vào mua thuốc."
    }
]

def main():
    hsk2_path = 'hsk2_vocab_data.json'
    with open(hsk2_path, 'r', encoding='utf-8') as f:
        vocab_data = json.load(f)

    # Filter out old lesson 11 items
    vocab_data = [item for item in vocab_data if str(item.get('lesson')) != '11']

    # Find insertion index (after lesson 10 items)
    insert_idx = 0
    for idx, item in enumerate(vocab_data):
        if str(item.get('lesson')) == '10':
            insert_idx = idx + 1

    # Insert new lesson 11 items
    vocab_data[insert_idx:insert_idx] = lesson11_vocab

    with open(hsk2_path, 'w', encoding='utf-8') as f:
        json.dump(vocab_data, f, ensure_ascii=False, indent=2)

    print(f"✅ Đã cập nhật {hsk2_path} với {len(lesson11_vocab)} từ vựng HSK 2 Bài 11.")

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

    print("🎉 Hoàn tất toàn bộ cập nhật HSK 2 Bài 11!")

if __name__ == '__main__':
    main()
