import requests,json

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

python_object = response.json()
json_string = json.dumps(python_object,indent=4)

# print(json_string)

# print(python_object[0])
for key,value in python_object[0].items():
    if isinstance(value, dict):
        print(f"{key}:")

        for sub_key, sub_value in value.items():
            if isinstance(sub_value,dict):
                print(f"{sub_key}:")

                for sup_key, sup_value in sub_value.items():
                    print(f"    {sup_key}: {sup_value}")
            else:
                print(f"    {sub_key}: {sub_value}")

    else:
        print(f"{key}: {value}")