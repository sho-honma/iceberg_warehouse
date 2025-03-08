import avro.datafile
import avro.io
import json
import pprint
import os
import glob
import shutil

# bytes型をシリアライズできるように変換するカスタムエンコーダ
def bytes_to_str(obj):
    if isinstance(obj, bytes):
        return obj.decode('utf-8', errors='ignore')  # バイトデータを文字列に変換
    raise TypeError(f'Object of type {obj.__class__.__name__} is not serializable')


files = glob.glob("./metadata/raw_metadata/*")
# 処理対象のファイル
# filename = "./metadata/raw_metadata/0230ea0f-8192-48b2-8342-d63bf2d1612f-m0.avro"
for file in files:
    if file.endswith(".avro"):
       basename = os.path.splitext(os.path.basename(file))[0]
       # ファイルをバイナリモードで読み込む
       with open(file, "rb") as f:
           # リーダーを作成
           reader = avro.datafile.DataFileReader(f, avro.io.DatumReader())
       
           # データを取得。dict型で取得できる
           data_list = []
           for data in reader:
               data_list.append(data)
       
           # スキーマを取得
           schema_str = reader.meta['avro.schema']
           schema_json = json.loads(schema_str)
       
           # データとスキーマを1つの辞書にまとめる
           output_data = {
               "data": data_list,
               "schema": schema_json
           }
       
           # 整形されたデータとスキーマをJSONファイルに書き込む
           with open(f"./metadata/converted_metadata/{basename}.json", "w") as json_file:
               json.dump(output_data, json_file, indent=4, default=bytes_to_str)  # カスタムエンコーダを使用

    elif file.endswith(".json"):
        shutil.copy(file, f'./metadata/converted_metadata/')
