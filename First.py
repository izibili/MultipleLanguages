# replacing unwanted data in a string
num = "+49 (176) 123-4567"
print(num)
num = (num.replace("+", "").replace(" ", "")
       .replace("(", "").replace(")", "")
       .replace("-", ""))
print(num)

# separating data that has values separated by commas
csv_file = "1234,Max,USA,1970-10-05,M"
print(f"Original unformatted data is: {csv_file}")
csv_file_updated = csv_file.split(",")
print(csv_file_updated)
ip = csv_file_updated[0]
dob = csv_file_updated[3]
print(ip)
dob_year = dob.split("-")[0]
dob_month = dob.split("-")[1]
dob_day = dob.split("-")[2]
print(f"\nBirth Year is: {dob_year}")
print(f"Birth Month is: {dob_month}")
print(f"Birth day is: {dob_day}")

print("\n==== new cleaning ====")
messy_data = "968-Maria, ( D@t@ Engineer ) ;; 27y "
print(messy_data)
clean_data = (messy_data.strip().replace(";", "").replace("(", "")
              .replace(")", "").replace("@", "a").replace("-", " ")
              .replace(",", "").replace("y", "")).split(" ")
name = clean_data[1].lower()
role = clean_data[3].lower() + " " + clean_data[4].lower()
age = clean_data[-1].lower()
print(f"Name: {name} | Role: {role} | Age: {age}")