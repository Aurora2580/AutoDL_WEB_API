from base import *

if __name__ == '__main__':
    info = list_instances()

    for i in info:
        print(format_instance_info(i))
        print("-" * 20)