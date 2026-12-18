from base import *

if __name__ == '__main__':
    uuid = get_instance_uuid()
    print(uuid)
    start_instance(uuid["vlm"], non_gpu=False)
    info = get_instance_info(uuid["vlm"])
    print(format_instance_info(info))