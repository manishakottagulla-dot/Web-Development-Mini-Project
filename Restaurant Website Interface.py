<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tasty Bites Restaurant</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <!-- Header Section -->
    <header>
        <h1>🍽 Tasty Bites</h1>

        <nav>
            <a href="#home">Home</a>
            <a href="#about">About</a>
            <a href="#menu">Menu</a>
            <a href="#services">Services</a>
            <a href="#gallery">Gallery</a>
            <a href="#contact">Contact</a>
        </nav>
    </header>

    <!-- Home Section -->
    <section id="home">
        <div class="home-content">
            <h2>Welcome to Tasty Bites</h2>
            <h3>Delicious Food, Happy Moments!</h3>
            <p>
                Enjoy fresh, delicious and healthy food
                prepared with love and care.
            </p>
            <a href="#menu" class="btn">Explore Menu</a>
        </div>
    </section>

    <!-- About Section -->
    <section id="about">
        <h2>About Our Restaurant</h2>

        <div class="about-content">
            <img src="https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=600">

            <div>
                <h3>Welcome to Our Restaurant</h3>
                <p>
                    Tasty Bites is a friendly restaurant
                    that serves delicious and fresh food.
                    We provide quality food and excellent
                    customer service.
                </p>

                <p>
                    Our goal is to make every customer
                    happy with tasty food and a comfortable
                    dining experience.
                </p>

                <a href="#contact" class="btn">Contact Us</a>
            </div>
        </div>
    </section>

    <!-- Menu Section -->
    <section id="menu">
        <h2>Our Special Menu</h2>
        <p class="description">
            Explore our delicious and popular dishes.
        </p>

        <div class="food-container">

            <div class="food">
                <img src="https://images.unsplash.com/photo-1513104890138-7c749659a591?w=400">
                <h3>Cheese Pizza</h3>
                <p>Fresh and cheesy pizza.</p>
                <h4>₹250</h4>
                <button>Order Now</button>
            </div>

            <div class="food">
                <img src="https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400">
                <h3>Veg Burger</h3>
                <p>Crispy and tasty burger.</p>
                <h4>₹150</h4>
                <button>Order Now</button>
            </div>

            <div class="food">
                <img src="https://images.unsplash.com/photo-1473093295043-cdd812d0e601?w=400">
                <h3>Italian Pasta</h3>
                <p>Creamy and delicious pasta.</p>
                <h4>₹200</h4>
                <button>Order Now</button>
            </div>

            <div class="food">
                <img src="https://images.unsplash.com/photo-1555939594-58d7cb561ad1?w=400">
                <h3>Grilled Chicken</h3>
                <p>Freshly grilled chicken.</p>
                <h4>₹300</h4>
                <button>Order Now</button>
            </div>

            <div class="food">
                <img src="https://images.unsplash.com/photo-1565958011703-44f9829ba187?w=400">
                <h3>Chocolate Cake</h3>
                <p>Soft and sweet chocolate cake.</p>
                <h4>₹120</h4>
                <button>Order Now</button>
            </div>

            <div class="food">
                <img src="https://images.unsplash.com/photo-1517701604599-bb29b565090c?w=400">
                <h3>Cold Coffee</h3>
                <p>Refreshing cold coffee.</p>
                <h4>₹100</h4>
                <button>Order Now</button>
            </div>

        </div>
    </section>

    <!-- Services Section -->
    <section id="services">
        <h2>Our Services</h2>

        <div class="service-container">

            <div class="service">
                <h3>🍕 Quality Food</h3>
                <p>We prepare fresh and tasty food.</p>
            </div>

            <div class="service">
                <h3>🚚 Fast Delivery</h3>
                <p>We deliver food to your doorstep.</p>
            </div>

            <div class="service">
                <h3>🎉 Party Events</h3>
                <p>We arrange birthday and family parties.</p>
            </div>

        </div>
    </section>

    <!-- Gallery Section -->
    <section id="gallery">
        <h2>Our Food Gallery</h2>

        <div class="gallery-container">

            <img src="https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=400">

            <img src="https://images.unsplash.com/photo-1498837167922-ddd27525d352?w=400">

            <img src="https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=400">

            <img src="https://images.unsplash.com/photo-1547592180-85f173990554?w=400">

        </div>
    </section>

    <!-- Review Section -->
    <section id="reviews">
        <h2>Customer Reviews</h2>

        <div class="review-container">

            <div class="review">
                <h3>Priya</h3>
                <p>⭐⭐⭐⭐⭐</p>
                <p>Very tasty food and excellent service.</p>
            </div>

            <div class="review">
                <h3>Rahul</h3>
                <p>⭐⭐⭐⭐⭐</p>
                <p>Beautiful atmosphere and delicious food.</p>
            </div>

            <div class="review">
                <h3>Mani</h3>
                <p>⭐⭐⭐⭐⭐</p>
                <p>Good quality food at affordable prices.</p>
            </div>

        </div>
    </section>

    <!-- Reservation Section -->
    <section id="reservation">
        <h2>Book Your Table</h2>

        <p>Reserve your table and enjoy delicious food.</p>

        <form>
            <label>Your Name</label>
            <input type="text" placeholder="Enter your name" required>

            <label>Email Address</label>
            <input type="email" placeholder="Enter your email" required>

            <label>Phone Number</label>
            <input type="tel" placeholder="Enter phone number">

            <label>Select Date</label>
            <input type="date">

            <label>Number of Guests</label>
            <select>
                <option>Select Guests</option>
                <option>1 Person</option>
                <option>2 Persons</option>
                <option>3 Persons</option>
                <option>4 Persons</option>
                <option>5 or More</option>
            </select>

            <label>Special Request</label>
            <textarea placeholder="Write your message"></textarea>

            <button type="submit">Book Now</button>
        </form>
    </section>

    <!-- Contact Section -->
    <section id="contact">
        <h2>Contact Us</h2>

        <p>📍 Location: Vijayawada</p>
        <p>📧 Email: tastybites@gmail.com</p>
        <p>📞 Phone: 9876543210</p>

        <h3>Opening Hours</h3>
        <p>Monday - Saturday: 10 AM - 10 PM</p>
        <p>Sunday: 11 AM - 11 PM</p>
    </section>

    <!-- Footer Section -->
    <footer>
        <h3>Tasty Bites Restaurant</h3>
        <p>Delicious Food, Happy Moments!</p>
        <p>© 2026 Tasty Bites. All Rights Reserved.</p>
    </footer>

</body>
</html>

# Style Sheet CSS 


/* Basic CSS */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

html {
    scroll-behavior: smooth;
}

body {
    font-family: Arial, sans-serif;
    background-color: #fff8f0;
    color: #333;
    line-height: 1.6;
    text-align: center;
}

/* Header Section */
header {
    background-color: #542b18;
    color: white;
    padding: 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
}

header h1 {
    font-size: 28px;
}

/* Navigation */
nav {
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
}

nav a {
    color: white;
    text-decoration: none;
    font-size: 16px;
    padding: 5px;
}

nav a:hover {
    color: #ffb347;
    border-bottom: 2px solid orange;
}

/* Home Section */
#home {
    background-color: #e8b88b;
    padding: 90px 20px;
}

.home-content h2 {
    font-size: 38px;
    color: #542b18;
    margin-bottom: 15px;
}

.home-content h3 {
    margin-bottom: 15px;
}

.home-content p {
    font-size: 18px;
    margin-bottom: 25px;
}

/* Common Button */
.btn {
    display: inline-block;
    background-color: #542b18;
    color: white;
    padding: 12px 25px;
    text-decoration: none;
    border-radius: 5px;
}

.btn:hover {
    background-color: #a64b20;
}

/* Common Section Styling */
section {
    padding: 45px 7%;
}

section h2 {
    color: #542b18;
    font-size: 28px;
    margin-bottom: 20px;
}

/* About Section */
.about-content {
    display: flex;
    align-items: center;
    gap: 30px;
    text-align: left;
    margin-top: 25px;
}

.about-content img {
    width: 45%;
    height: 280px;
    object-fit: cover;
    border-radius: 10px;
}

.about-content div {
    flex: 1;
}

.about-content h3 {
    margin-bottom: 15px;
    color: #a64b20;
}

.about-content p {
    margin-bottom: 15px;
}

/* Menu Section */
#menu {
    background-color: #fff0df;
}

.description {
    margin-bottom: 25px;
}

/* Grid Layout */
.food-container {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 25px;
    margin-top: 25px;
}

/* Food Cards */
.food {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    box-shadow: 0 3px 10px #ccc;
    transition: 0.3s;
}

.food img {
    width: 100%;
    height: 180px;
    object-fit: cover;
    border-radius: 8px;
}

.food h3 {
    color: #542b18;
    margin: 10px;
}

.food p {
    margin: 8px;
}

.food h4 {
    color: #a64b20;
    margin: 10px;
}

/* Food Card Hover */
.food:hover {
    transform: translateY(-8px);
    box-shadow: 0 5px 15px #aaa;
}

/* Buttons */
button {
    background-color: #542b18;
    color: white;
    padding: 10px 20px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    margin-top: 10px;
}

button:hover {
    background-color: #c56a32;
}

/* Services Section */
.service-container {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin-top: 25px;
}

.service {
    background-color: white;
    padding: 25px;
    border-radius: 10px;
    box-shadow: 0 2px 8px #ccc;
    transition: 0.3s;
}

.service h3 {
    color: #a64b20;
    margin-bottom: 10px;
}

.service:hover {
    background-color: #f7dfc7;
    transform: scale(1.04);
}

/* Gallery Section */
#gallery {
    background-color: #fff0df;
}

.gallery-container {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 15px;
}

.gallery-container img {
    width: 100%;
    height: 180px;
    object-fit: cover;
    border-radius: 10px;
    transition: 0.3s;
}

.gallery-container img:hover {
    transform: scale(1.05);
}

/* Review Section */
.review-container {
    display: flex;
    justify-content: center;
    gap: 20px;
    margin-top: 25px;
}

.review {
    background-color: white;
    padding: 20px;
    border-radius: 10px;
    flex: 1;
    box-shadow: 0 2px 8px #ccc;
}

.review h3 {
    color: #a64b20;
    margin-bottom: 10px;
}

.review:hover {
    background-color: #f7dfc7;
}

/* Reservation Section */
#reservation {
    background-color: #fff0df;
}

#reservation p {
    margin-bottom: 15px;
}

form {
    background-color: white;
    max-width: 500px;
    margin: 20px auto;
    padding: 25px;
    border-radius: 10px;
    box-shadow: 0 2px 10px #ccc;
    text-align: left;
}

form label {
    display: block;
    margin-top: 12px;
    font-weight: bold;
}

form input,
form select,
form textarea {
    width: 100%;
    padding: 12px;
    margin-top: 5px;
    border: 1px solid #ccc;
    border-radius: 5px;
    font-size: 15px;
}

form textarea {
    height: 90px;
    resize: vertical;
}

form input:focus,
form select:focus,
form textarea:focus {
    outline: none;
    border-color: #a64b20;
}

form button {
    width: 100%;
    margin-top: 20px;
}

/* Contact Section */
#contact {
    background-color: #fff8f0;
}

#contact p {
    margin: 10px;
}

/* Footer Section */
footer {
    background-color: #542b18;
    color: white;
    padding: 25px;
}

footer h3 {
    margin-bottom: 10px;
}

footer p {
    margin: 5px;
}

/* Tablet Media Query */
@media (max-width: 900px) {

    .food-container {
        grid-template-columns: repeat(2, 1fr);
    }

    .service-container {
        grid-template-columns: repeat(2, 1fr);
    }

    .gallery-container {
        grid-template-columns: repeat(2, 1fr);
    }

    .about-content {
        gap: 20px;
    }

    .review-container {
        flex-wrap: wrap;
    }

}

/* Mobile Media Query */
@media (max-width: 600px) {

    header {
        flex-direction: column;
        gap: 15px;
    }

    nav {
        justify-content: center;
        gap: 12px;
    }

    nav a {
        font-size: 14px;
    }

    #home {
        padding: 60px 15px;
    }

    .home-content h2 {
        font-size: 26px;
    }

    .home-content h3 {
        font-size: 18px;
    }

    section {
        padding: 35px 15px;
    }

    section h2 {
        font-size: 24px;
    }

    .about-content {
        flex-direction: column;
        text-align: center;
    }

    .about-content img {
        width: 100%;
        height: 220px;
    }

    .food-container {
        grid-template-columns: 1fr;
    }

    .service-container {
        grid-template-columns: 1fr;
    }

    .gallery-container {
        grid-template-columns: 1fr;
    }

    .gallery-container img {
        height: 220px;
    }

    .review-container {
        flex-direction: column;
    }

    form {
        padding: 18px;
    }

    footer {
        font-size: 14px;
    }

}

/* Small Mobile Screens */
@media (max-width: 400px) {

    header h1 {
        font-size: 23px;
    }

    nav {
        gap: 8px;
    }

    nav a {
        font-size: 12px;
    }

    .home-content h2 {
        font-size: 23px;
    }

    .food img {
        height: 160px;
    }

    button {
        padding: 9px 15px;
    }

}
