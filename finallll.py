import requests

res_parse_list = []
response = requests.get("https://porsche.ua/model/911")

response_text = response.text

response_parse = response_text.split("<strong>")

for parse_elem_1 in response_parse:
    if parse_elem_1.startswith("1"):
        # print(parse_elem_1)
        for parse_elem_2 in parse_elem_1.split("</strong>"):
            # print(parse_elem_2)
            if parse_elem_2.startswith("1") and parse_elem_2[0].isdigit():
                # print(parse_elem_2)
                res_parse_list.append(parse_elem_2)

porsche = res_parse_list[0]
print("Ціна даної машини-",porsche)

def func():
    Salary = int(input("Введіть вашу зарплату-"))
    Percent = int(input("Скільки ви витрачаєте за місять віцотків на базові потреби-"))
    Save = Salary - (Percent / 100 * Salary)
    porschee = int(porsche.replace(" ",""))

    print("Ви змогли зберегти -", Save, "UAH")
    years = porschee / Save / 12
    print("Щоб заробити на цю машина вам потрібно", round(years, 2))

func()

