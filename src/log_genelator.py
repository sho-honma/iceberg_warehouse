from confluent_kafka import Producer
import socket
import random
import json



conf = {'bootstrap.servers': 'broker:9092',
        'client.id': socket.gethostname()}

producer = Producer(conf)

def acked(err, msg):
    if err is not None:
        print("Failed to deliver message: %s: %s" % (str(msg), str(err)))
    else:
        print("Message produced: %s" % (str(msg)))


def iot_json_data(count):
    iot_items = json.dumps({
        'items': [{
            'id': i,                            # id   # IoT設置場所　　　　：都道府県名をランダムに割当
            'vol_1': random.uniform(100, 200),  # IoT値−１　　　　　  ：100-200の間の値をランダムに割当（小数点以下、14桁）
            'vol_2': random.uniform(50, 90),
            'word':  'pokepokepokepoke' # IoT値−２　　　　　　：50-90の間の値をランダムに割当（小数点以下、14桁）
            } 
            for i in range(count)
        ]
    }, ensure_ascii=False).encode('utf-8')
    return iot_items
hoge = iot_json_data(5)
print(hoge)
# producer.produce("sample-topic", value=hoge, callback=acked)

# # Wait up to 1 second for events. Callbacks will be invoked during
# # this method call if the message is acknowledged.
# producer.poll(1)