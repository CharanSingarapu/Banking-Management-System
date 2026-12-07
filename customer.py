from validation import validate_customer  # validation.py nunchi customer validation function import chestham.


class Customer:  # Customer details kosam blueprint.
    def __init__(self, customer_id, name, age, mobile, email, address):  # New object create ayinappudu automatic ga call ayye initializer.
        self.customer_id = customer_id  # Ee specific customer ki ID assign chestham.
        self.update_customer(name, age, mobile, email, address)  # Validation tho details set chestham.


    def update_customer(self, name, age, mobile, email, address):  # Existing customer details modify chese method.
        validate_customer(name, age, mobile, email, address)  # Change mundu anni fields check chestham.
        self.name = name.strip()  # Peru pakkana spaces remove chesi store chestham.
        self.age = age  # Age ni object lo store chestham.
        self.mobile = mobile  # Mobile number string ga store chestham.
        self.email = email  # Email ni store chestham.
        self.address = address.strip()  # Address store chestham.


    def display_customer(self):  # Customer information print chese method.
        print(self)  # print(object) automatically __str__ ni call chestundi.


    def __str__(self):  # Object ni readable string ga convert chese magic method.
        return f"ID: {self.customer_id}, Name: {self.name}, Age: {self.age}, Mobile: {self.mobile}, Email: {self.email}, Address: {self.address}"  # f-string lo customer values insert chestham.


    def __repr__(self):  # Debugging kosam short object representation.
        return f"Customer({self.customer_id!r})"  # !r ID ni repr format lo chupistundi.


    def to_dict(self):  # Object ni JSON lo save cheyyagalige dictionary ga marchutham.
        return dict(customer_id=self.customer_id, name=self.name, age=self.age, mobile=self.mobile, email=self.email, address=self.address)  # Anni customer attributes dictionary lo return chestham.
