import requests
import os

TOKEN = os.getenv('SM_MS_TOKEN')
url = "https://s.ee/api/v1/files"
headers = {"Authorization": TOKEN}


def fetch_all_files():
    page = 1
    all_data = []
    while True:
        params = {"page": page}
        response = requests.get(url, headers=headers, params=params)

        if response.status_code != 200:
            print(f"请求失败，状态码: {response.status_code}, 错误信息: {response.text}")
            break

        data = response.json()
        items = data.get('data', [])

        if not items:
            print(f"第 {page} 页无数据，翻页结束")
            break

        all_data.extend(items)
        print(f"第 {page} 页获取到 {len(items)} 条记录，累计 {len(all_data)} 条")
        page += 1

    return all_data


def download_file(url, filename):
    filename = filename.lower()
    filepath = os.path.join("images", filename)

    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        return True
    else:
        return False


if __name__ == "__main__":
    all_data = fetch_all_files()
    print(f"总计获取到 {len(all_data)} 条记录")

    if not os.path.exists("images"):
        os.makedirs("images")

    c = 0
    for item in all_data:
        filename = item['filename']
        file_url = item['url']
        c += 1

        ok = download_file(file_url, filename)
        status = "成功" if ok else "失败"
        print(f"\n[{c}/{len(all_data)}] {status} | {filename}")
        print(f"  URL: {file_url}")
        print("-" * 60)
