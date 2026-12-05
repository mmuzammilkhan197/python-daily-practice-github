def student(**details):
    print("=" * 40)
    for key, value in details.items():
        print(key, ":", value)


student(name="Muzammil", age=22, city="Karachi", phone_number="03322196567")
student(name="Ali", age=24, city="Lahore", phone_number="03322146567")
student(name="Ahmed", age=19, city="Karachi", phone_number="03322196567")
student(name="Kashif", age=42, city="London", phone_number="03324196567")
