
import sys
import os
import glob
from espnet2.bin.tts_train import main as tts_train_main

# 경로 설정
exp_dir = r"C:\Users\7313-003\IdeaProjects\2025_03_27_test_chatbot\.idea\exp"
token_list_path = r"C:\Users\7313-003\IdeaProjects\2025_03_27_test_chatbot\.idea\data\token_list\token_list.txt"
train_config_path = r"C:\Users\7313-003\IdeaProjects\2025_03_27_test_chatbot\espnet\egs2\ljspeech\tts1\conf\tuning\train_jets.yaml"
stats_config_path = r"C:\Users\7313-003\IdeaProjects\2025_03_27_test_chatbot\espnet\egs2\ljspeech\tts1\conf\tuning\train_jets_stats_only.yaml"

train_wav_scp = "dump/raw/train/wav.scp"
train_text = "dump/raw/train/text"
valid_wav_scp = "dump/raw/valid/wav.scp"
valid_text = "dump/raw/valid/text"

os.makedirs(exp_dir, exist_ok=True)

# -----------------------------------
# 1단계: 통계 수집
# -----------------------------------
print("✅ [1단계] 통계 수집 시작...")

sys.argv = [
    "tts_train",
    "--train_data_path_and_name_and_type", f"{train_wav_scp},speech,sound",
    "--train_data_path_and_name_and_type", f"{train_text},text,text",
    "--valid_data_path_and_name_and_type", f"{valid_wav_scp},speech,sound",
    "--valid_data_path_and_name_and_type", f"{valid_text},text,text",

    "--config", stats_config_path,
    "--output_dir", exp_dir,
    "--ngpu", "1",
    "--num_workers", "2",
    "--token_type", "word",
    "--token_list", token_list_path,
    "--collect_stats", "true"
]

tts_train_main()

# -----------------------------------
# 통계 파일 자동 탐색
# -----------------------------------
stats_files = glob.glob(os.path.join(exp_dir, "stats*.npz"))
if not stats_files:
    raise FileNotFoundError("❌ stats 파일을 찾을 수 없습니다.")
stats_file = stats_files[0]
print(f"📊 [1단계 완료] stats 파일: {stats_file}")

# -----------------------------------
# 2단계: 학습 시작
# -----------------------------------
print("🚀 [2단계] 학습 시작...")

sys.argv = [
    "tts_train",
    "--train_data_path_and_name_and_type", f"{train_wav_scp},speech,sound",
    "--train_data_path_and_name_and_type", f"{train_text},text,text",
    "--valid_data_path_and_name_and_type", f"{valid_wav_scp},speech,sound",
    "--valid_data_path_and_name_and_type", f"{valid_text},text,text",

    "--config", train_config_path,
    "--output_dir", exp_dir,
    "--ngpu", "1",
    "--num_workers", "2",
    "--token_type", "char",
    "--token_list", token_list_path,
    "--collect_stats", "false",
    "--stats_file", stats_file
]

tts_train_main()
print("✅ [2단계 완료] 학습이 완료되었습니다.")




