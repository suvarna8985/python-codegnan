# booking movie ticket using OOP

class Movie():
    def __init__(self, name, time, price, seats):
        self.name = name
        self.time = time
        self.ticket_price = price
        self.seats = seats

    def display_movie(self):
        print("Movie Name:", self.name)
        print("Show time:", self.time)
        print("Ticket Price:", self.ticket_price)
        print("Available Seats:", self.seats)
        print("----------------------")

    def book_ticket(self):
        tickets = int(input("Enter how many tickets: "))

        if tickets <= self.seats:
            total = tickets * self.ticket_price
            self.seats = self.seats - tickets
            print("Booking Success")
            print("Total amount is:", total)
        else:
            print("Seats not available")


class Theatre():
    def __init__(self):
        self.movies = []

    def add_movie(self, movie):
        self.movies.append(movie)

    def show_movies(self):
        for movie in self.movies:
            movie.display_movie()


# Creating movie objects
m1 = Movie("RRR", "10:30", 150, 50)
m2 = Movie("Bahubali", "2:00", 200, 40)

# Creating theatre object
t1 = Theatre()

# Adding movies to theatre
t1.add_movie(m1)
t1.add_movie(m2)

# Show all movies
t1.show_movies()

# Booking ticket
m1.book_ticket()
