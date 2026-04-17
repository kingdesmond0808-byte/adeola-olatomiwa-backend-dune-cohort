from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home (request):
    return HttpResponse("<h1>Welcome to TORILOSHOP</h1>" \
    "<p>Upgrade your everyday experience with our high-quality product, designed for reliability, style, and performance. Built with premium materials, it delivers durability and efficiency you can trust. Whether for daily use or special needs, this product offers the perfect balance of functionality and value. </p>" \
    "<a href='/about/'>About Us</a> <a href='/product/'>Products</a> " )  
def product_list (request):
    return HttpResponse ("</h1>THIS ARE THE PRODUCT WE HAVE"\
    "<ul>"
    "<li>Phone</li>"
    "<li>Laptop</li>"
    "<li>Headphone</li>"
    "<li>Earpods</li>"
    "</ul>"
    "<a href='/'>Home</a> <a href='/about/'>About us</a>"\
)

def about (request):
    return HttpResponse("<h1>ABOUT US</h1>"
    "<p>At TORILOSHOP, we are passionate about providing our customers with the best products and exceptional service. Our mission is to enhance your everyday life with high-quality, reliable, and stylish products that meet your needs and exceed your expectations. We believe in building lasting relationships with our customers by offering a seamless shopping experience, competitive prices, and a commitment to customer satisfaction. Thank you for choosing TORILOSHOP as your trusted source for all your product needs.</p>"
    "<a href='/'>Home</a> <a href='/product/'>Products</a> ")



