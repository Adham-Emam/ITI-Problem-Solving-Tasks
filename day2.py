class Vehicle:
    total_vehicles = 0

    def __init__(self, vehicle_id, brand, model, rental_price_per_day):
        self._vehicle_id = vehicle_id
        self._is_available = True
        self._is_rented = False
        self.model = model
        self.brand = brand
        self.rental_price_per_day = rental_price_per_day
        Vehicle.total_vehicles += 1

    def rent(self):
        if self._is_rented:
            print("Car")
        self._is_rented = not self._is_rented

    def return_vehicle(self):
        self._is_available = True
        self._is_rented = False

    def calculate_rental_cost(self, days):
        return days * self.rental_price_per_day

    def get_details(self):
        return f"""Model: {self.model}
                \nBrand: {self.brand}
                \nAvailable: {"Yes" if self._is_available else "No"}
                """

    def __str__(self):
        return f"Total vehicles: {Vehicle.total_vehicles}"


class Car(Vehicle):
    rental_price_multiplier = 1

    def __init__(self, vehicle_id, brand, model, rental_price_per_day, num_doors):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.num_doors = num_doors

    def calculate_rental_cost(self, days):
        return super().calculate_rental_cost(days) * self.rental_price_multiplier


class Motorcycle(Vehicle):
    rental_price_multiplier = 0.7

    def __init__(self, vehicle_id, brand, model, rental_price_per_day, engine_cc):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.engine_cc = engine_cc

    def calculate_rental_cost(self, days):
        return super().calculate_rental_cost(days) * self.rental_price_multiplier


class Truck(Vehicle):
    rental_price_multiplier = 1.5

    def __init__(
        self, vehicle_id, brand, model, rental_price_per_day, cargo_capacity_tons
    ):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.cargo_capacity_tons = cargo_capacity_tons

    def calculate_rental_cost(self, days):
        return super().calculate_rental_cost(days) * self.rental_price_multiplier


###################################################################


class CustomRange:
    def __init__(self, stop, start=0, step=1):
        self.step = step

        if self.step > 0:
            self.start = min(start, stop)
            self.stop = max(start, stop)
        elif self.step < 0:
            self.start = max(start, stop)
            self.stop = min(start, stop)
        else:
            raise ValueError("Step cannot be Zero")

    def __iter__(self):
        self._initial_start = self.start
        return self

    def __next__(self):
        if self.step > 0:
            if self.start <= self.stop:
                num = self.start
                self.start += self.step
                return num
            else:
                raise StopIteration
        elif self.step < 0:
            if self.start >= self.stop:
                num = self.start
                self.start += self.step
                return num
            else:
                raise StopIteration

    def reset(self):
        self.start = self._initial_start


class EvenNumbers(CustomRange):

    def __next__(self):
        if self.step > 0:
            if self.start <= self.stop:
                num = self.start
                self.start += self.step
                if num % 2 == 0:
                    return num
            else:
                raise StopIteration
        elif self.step < 0:
            if self.start >= self.stop:
                num = self.start
                self.start += self.step
                if num % 2 == 0:
                    return num
            else:
                raise StopIteration


###################################################################


def read_file_lines(filename):
    with open(filename, "r") as file:
        for line in file:
            yield line.strip()


def filter_lines(filename, keyword):
    with open(filename, "r") as file:
        for line in file:
            if keyword in line:
                yield line.strip()


def strip_lines(filename):
    with open(filename, "r") as file:
        for line in file:
            yield line.strip()


def number_lines(filename):
    with open(filename, "r") as file:
        for index, line in enumerate(file, start=1):
            yield f"{index}: {line.strip()}"


def chunk_lines(filename, chunk_size):
    with open(filename, "r") as file:
        while True:
            chunk = file.read(chunk_size)
            if not chunk:
                break
            yield chunk


###################################################################


import time


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"Execution time: {round( end - start,2)} seconds")
        return result

    return wrapper


def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Function '{func.__name__}' called with arguments: {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"Function '{func.__name__}' returned: {result}")
        return result

    return wrapper


def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        print(f"Function '{func.__name__}' has been called {wrapper.call_count} times")
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def debug(func):
    def wrapper(*args, **kwargs):
        print(f"Function '{func.__name__}' called with arguments: {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"Function '{func.__name__}' returned: {result}")
        return result

    return wrapper


def slow_down(func):
    def wrapper(*args, **kwargs):
        time.sleep(1)
        return func(*args, **kwargs)

    return wrapper


###################################################################


class Product:
    def __init__(self, product_id, name, price, stock, category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category
        self._is_available = stock > 0

    def add_stock(self, quantity):
        if quantity > 0:
            self.stock += quantity

    def reduce_stock(self, quantity):
        if 0 < quantity <= self.stock:
            self.stock -= quantity

    def apply_discount(self, percentage):
        if 0 < percentage < 100:
            discount_amount = self.price * (percentage / 100)
            self.price -= discount_amount

    def __str__(self):
        return f"Product ID: {self.product_id}, Name: {self.name}, Price: {self.price}, Stock: {self.stock}, Category: {self.category}, Available: {'Yes' if self._is_available else 'No'}"

    def __repr__(self):
        return f"Product({self.product_id}, {self.name}, {self.price}, {self.stock}, {self.category})"

    def __eq__(self, other):
        if isinstance(other, Product):
            return self.product_id == other.product_id
        return False


class Review:
    def __init__(self, user, rating, comment):
        self.user = user
        self.rating = rating
        self.comment = comment

    @property
    def is_positive(self):
        return self.rating >= 4


def ProductWithReviews(Product):
    def __init__(self, product_id, name, price, stock, category):
        super().__init__(product_id, name, price, stock, category)
        self.reviews = []

    def add_review(self, review):
        if isinstance(review, Review):
            self.reviews.append(review)

    def average_rating(self):
        if not self.reviews:
            return 0
        total_rating = sum(review.rating for review in self.reviews)
        return total_rating / len(self.reviews)

    def get_review_summary(self):
        positive_reviews = sum(1 for review in self.reviews if review.is_positive)
        negative_reviews = len(self.reviews) - positive_reviews
        return {
            "total_reviews": len(self.reviews),
            "positive_reviews": positive_reviews,
            "negative_reviews": negative_reviews,
        }


class Cart:
    def __init__(self):
        self.items = {}

    def add_product(self, product, quantity=1):
        if isinstance(product, Product) and quantity > 0:
            self.items.append((product, quantity))

    def remove_product(self, product):
        self.items = [item for item in self.items if item[0] != product]

    def update_quantity(self, product, quantity):
        for index, (item_product, item_quantity) in enumerate(self.items):
            if item_product == product:
                if quantity > 0:
                    self.items[index] = (item_product, quantity)
                else:
                    self.remove_product(product)
                break

    def get_total(self):
        total = 0
        for product, quantity in self.items.items():
            total += product.price * quantity
        return total

    def clear_cart(self):
        self.items.clear()

    def __len__(self):
        return len(self.items)


###################################################################


def infinite_counter(start=0, step=1):
    current = start - step

    def wrapper():
        nonlocal current
        current += step
        return current

    return wrapper
