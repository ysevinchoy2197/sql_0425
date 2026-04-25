CREATE TABLE IF NOT EXISTS users(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	username TEXT,
	email TEXT UNIQUE,
	age INTEGER CHECK(age > 18 AND age < 90),
	balance INTEGER CHECK(balance > 0),
	status TEXT CHECK(status IN ('active', 'blocked'))
);


CREATE TABLE IF NOT EXISTS product(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	sku TEXT UNIQUE,
	name TEXT NOT NULL,
	price INTEGER CHECK(price > 0),
	stock INTEGER CHECK(stock >= 0),
	discount_pct INTEGER(discount_pct >= 100)
);

	

CREATE TABLE IF NOT EXISTS orders(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	order_code INTEGER,
	user_id INTEGER NOT NULL,
	product_id INTEGER,
	quantity INTEGER CHECK(quantity >= 1),
	status TEXT CHECK(status IN ('pending', 'shipped', 'done'))
);


CREATE TABLE IF NOT EXISTS reviews(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	user_id INTEGER,
	product_id INTEGER,
	rating INTEGER CHECK(rating > 1 and rating < 5),
	comment TEXT CHECK(comment >= 10),
	helpful_count INTEGER(helpful_count >= 0),
);
	
	
CREATE TABLE IF NOT EXISTS tickets(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	user_id INTEGER,
	subject TEXT CHECK(subject >= 5),
	priority TEXT,
	status TEXT CHECK(status IN ('open', 'in_progress', 'closed'))
