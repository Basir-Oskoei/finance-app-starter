
INSERT OR IGNORE INTO users(id, email, password_hash) VALUES (1, 'demo@example.com', '$2b$12$YF1Hc4v1pV4j8n7H5oZV9u3h8v9T2gk3dS4o7Vf8Y9XJwq0a0a0aO'); -- bcrypt for 'password'

INSERT OR IGNORE INTO categories(user_id, name, type) VALUES
 (1,'Salary','income'),
 (1,'Food','expense'),
 (1,'Rent','expense'),
 (1,'Entertainment','expense'),
 (1,'Transport','expense'),
 (1,'Utilities','expense');

INSERT INTO budgets(user_id, category_id, month, year, amount)
SELECT 1, c.id, strftime('%m','now'), strftime('%Y','now'), 
CASE c.name
 WHEN 'Food' THEN 250.0
 WHEN 'Rent' THEN 900.0
 WHEN 'Entertainment' THEN 120.0
 WHEN 'Transport' THEN 80.0
 WHEN 'Utilities' THEN 150.0
 ELSE 0.0 END
FROM categories c
WHERE c.user_id = 1 AND c.type='expense';
