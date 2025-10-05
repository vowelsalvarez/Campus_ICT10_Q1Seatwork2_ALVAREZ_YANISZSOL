# main.py

# String - Name of the restaurant
restaurant_name = "The Food Hub"

# String - Owner's name
owner_name = "Jamie Cruz"

# Integer - Year restaurant was established
year_established = 2022

# Float - Price of the popular item
popular_item_price = 89.99

# Boolean - Does the restaurant offer delivery?
has_delivery = True

# List - Product names
product_names = ["Chicken Alfredo", "Beef Tapa", "Pancit Bihon"]

# Dictionary - Business hours
business_hours = {
    "open": "10:00 AM",
    "close": "9:00 PM"
}

# Dictionary - Menu prices
menu_prices = {
    "Chicken Alfredo": 89.99,
    "Beef Tapa": 79.50,
    "Pancit Bihon": 65.00,
    "Buko Juice": 25.00,
    "Mineral Water": 15.00
}



# Float - Tax rate
tax_rate = 0.08


menu_rows = ""
for item, price in menu_prices.items():
    menu_rows += f"<tr><td>{item}</td><td>₱{price:.2f}</td></tr>\n"

# Delivery status text
delivery_text = "Delivery Available" if has_delivery else "No Delivery Available"

# HTML content
html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{restaurant_name}</title>
 
</head>
<body>
  <div class="container mt-4 text-center">
    <div class="bg-primary text-white p-4 rounded shadow">
      <h1 class="mb-0">🍽️ {restaurant_name}</h1>
      <p class="mb-0">Owner: {owner_name}</p>
      <small>Since {year_established}</small>
    </div>

    <div class="table-responsive mt-4">
      <table class="table table-bordered">
        <thead class="table-light">
          <tr>
            <th>Product Name</th>
            <th>Price (₱)</th>
          </tr>
        </thead>
        <tbody>
          {menu_rows}
        </tbody>
      </table>
    </div>

    <p class="mt-3">Open: {business_hours['open']} - {business_hours['close']}</p>
    <p class="fw-bold text-info">{delivery_text}</p>
  </div>

  
"""




