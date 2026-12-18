import requests
import os
import time

TOKEN = os.getenv("AUTODL_TOKEN")

BASE_URL = "https://www.autodl.com/api/v1/sub_user"

WAIT_TIME = 1
HTTP_ERROR_WAIT_TIME = 5

headers = {
    "Authorization": TOKEN
}

STATUS_CODE = {
    "request_start_error": "InternalError",
    "request_start_success": "Success",
    "request_already_started": "BadRequest",

    "request_stop_success": "Success",
    "request_already_stopped": "BadRequest",

    "info_status_started": "running",
    "info_status_starting": "starting",

    "info_status_stopped": "shutdown",
    "info_status_stopping": "shutting_down",

    "info_status_not_found": "not_found",
}


def list_instances(retry=-1):
    response = None

    while retry != 0:
        response = requests.get(
            f"{BASE_URL}/instance/pro",
            headers=headers,
            timeout=30
        )

        if response.status_code != 200:
            print("HTTP Status:", response.status_code)
            time.sleep(HTTP_ERROR_WAIT_TIME)
        else:
            break

        retry -= 1

    if response is None or response.status_code != 200:
        return []

    result = response.json()
    return result["data"]["list"]


def get_instance(uuid, retry=-1):
    for instance in list_instances(retry):
        if instance["uuid"] == uuid:
            return instance


def get_instance_info(uuid, retry=-1):
    instance = get_instance(uuid, retry)

    if instance is None:
        print("Instance not found.")
        return {"status": STATUS_CODE["info_status_not_found"]}
    else:
        return instance

def format_instance_info(info):
    if info is None:
        return "Instance not found."
    return f"Name: {info['name']}\nStatus: {info['status']}\nStart Mode: {info['start_mode']}\nGPU: {info['snapshot_gpu_alias_name']}\nSSH Command: {info['ssh_command']}\nRoot Password: {info['root_password']}"

def get_instance_uuid(retry=-1):
    uuid = {}

    for instance in list_instances(retry):
        uuid[instance["name"]] = instance["uuid"]

    return uuid


def _start_instance(uuid, non_gpu=False):
    payload = {
        "instance_uuid": uuid,
        "payload": "non_gpu" if non_gpu else ""
    }

    response = requests.post(
        f"{BASE_URL}/instance/pro/power_on",
        headers=headers,
        json=payload,
        timeout=30
    )

    return response.status_code, response


def start_instance(uuid, non_gpu=False, retry=-1):

    status = get_instance_info(uuid, retry)["status"]

    if status == STATUS_CODE["info_status_not_found"]:
        print("Instance not found.")
        return -1

    if status == STATUS_CODE["info_status_stopping"]:
        print("Instance is stopping. Please wait.")
        return -1

    if status == STATUS_CODE["info_status_started"] or status == STATUS_CODE["info_status_starting"]:
        print("Instance is already running.")
        return 0

    while retry != 0:
        status_code, response = _start_instance(uuid, non_gpu)

        if status_code != 200:
            print("HTTP Error:", status_code)
            time.sleep(HTTP_ERROR_WAIT_TIME)
        else:
            response = response.json()

            if response.get("code") == STATUS_CODE["request_start_success"] or response.get("code") == STATUS_CODE["request_already_started"]:
                print("Instance started successfully.")
                return 0
            else:
                print("Failed to start instance.", "retry", retry, "message", response["msg"])
                time.sleep(WAIT_TIME)

        retry -= 1

    return -1


def _stop_instance(uuid):
    payload = {
        "instance_uuid": uuid,
        "payload": ""
    }

    response = requests.post(
        f"{BASE_URL}/instance/pro/power_off",
        headers=headers,
        json=payload,
        timeout=30
    )

    return response.status_code, response


def stop_instance(uuid, retry=-1):

    status = get_instance_info(uuid, retry)["status"]

    if status == STATUS_CODE["info_status_not_found"]:
        print("Instance not found.")
        return -1

    if status == STATUS_CODE["info_status_starting"]:
        print("Instance is starting. Please wait.")
        return -1

    if status == STATUS_CODE["info_status_stopped"] or status == STATUS_CODE["info_status_stopping"]:
        print("Instance is already stopped.")
        return 0

    while retry != 0:
        status_code, response = _stop_instance(uuid)

        if status_code != 200:
            print("HTTP Error:", status_code)
            time.sleep(HTTP_ERROR_WAIT_TIME)
        else:
            response = response.json()

            if response.get("code") == STATUS_CODE["request_stop_success"] or response.get("code") == STATUS_CODE["request_already_stopped"]:
                print("Instance stopped successfully.")
                return 0
            else:
                print("Failed to stop instance.", "retry", retry, "message", response["msg"])
                time.sleep(WAIT_TIME)

        retry -= 1

    return -1