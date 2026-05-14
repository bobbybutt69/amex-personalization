-- Add sample cardmembers with realistic annual spend
INSERT INTO cardmembers VALUES
(1, 'Sofia Rodriguez', 'Toronto', 43.6629, -79.3957, 'Cobalt', '2022-01-15', 8500),
(2, 'James Chen', 'Toronto', 43.6629, -79.3957, 'Gold', '2021-06-20', 15200),
(3, 'Emma Wilson', 'Vancouver', 49.2827, -123.1207, 'Platinum', '2020-03-10', 28000),
(4, 'Marcus Thompson', 'Toronto', 43.6629, -79.3957, 'Gold', '2023-02-01', 12000),
(5, 'Lisa Park', 'Toronto', 43.6629, -79.3957, 'Cobalt', '2022-11-12', 6500);

-- Add sample transactions with realistic patterns
INSERT INTO transactions VALUES
(1, 1, 24.50, 'Dining', 'Terroni', 43.6442, -79.3957, '2024-01-05'),
(2, 1, 28.75, 'Dining', 'Eataly', 43.6429, -79.3964, '2024-01-12'),
(3, 1, 22.30, 'Dining', 'Bar Hop', 43.6419, -79.3967, '2024-01-19'),
(4, 1, 45.00, 'Grocery', 'Loblaws', 43.6500, -79.3900, '2024-02-03'),
(5, 1, 32.50, 'Dining', 'Canoe', 43.6420, -79.3870, '2024-02-10'),
(6, 2, 185.00, 'Travel', 'Air Canada', 43.6777, -79.6248, '2024-01-02'),
(7, 2, 125.50, 'Travel', 'Hilton Toronto', 43.6426, -79.3871, '2024-01-05'),
(8, 2, 95.30, 'Travel', 'Delta Airlines', 43.6777, -79.6248, '2024-01-15'),
(9, 2, 250.00, 'Travel', 'Four Seasons', 43.6177, -79.2867, '2024-02-01'),
(10, 3, 120.00, 'Retail', 'Lululemon', 49.2827, -123.1207, '2024-01-08'),
(11, 3, 89.99, 'Fitness', 'Planet Fitness', 49.2827, -123.1207, '2024-01-15'),
(12, 3, 65.00, 'Grocery', 'Whole Foods', 49.2827, -123.1207, '2024-01-20'),
(13, 3, 450.00, 'Fitness', 'Equinox', 49.2827, -123.1207, '2024-02-01'),
(14, 4, 55.30, 'Automotive', 'Shell Gas', 43.6629, -79.3957, '2024-01-10'),
(15, 4, 120.00, 'Automotive', 'Canadian Tire', 43.6629, -79.3957, '2024-01-18'),
(16, 4, 62.80, 'Automotive', 'Petro Canada', 43.6629, -79.3957, '2024-01-25'),
(17, 5, 150.00, 'Entertainment', 'Raptors Game', 43.6426, -79.3871, '2024-01-12'),
(18, 5, 85.30, 'Retail', 'Zara', 43.6629, -79.3957, '2024-01-15'),
(19, 5, 220.00, 'Entertainment', 'Cineplex', 43.6629, -79.3957, '2024-01-20');

-- Add offers with better descriptions (Spotify/Starbucks style)
INSERT INTO offers VALUES
(1, '5X Dining Rewards', 'Dining', 28, 15, 50, 'Earn 5X points when you treat yourself to dining'),
(2, 'Travel Like a VIP', 'Travel', 50, 100, 500, 'Double your rewards on flights and hotels - explore more'),
(3, 'Fitness Champion Bonus', 'Fitness', 20, 50, 200, 'Stay fit, earn more - 2X points at fitness clubs'),
(4, 'Drive Smart Rewards', 'Automotive', 15, 40, 150, '4X points on gas and auto - every fill counts'),
(5, 'Entertainment Nights', 'Entertainment', 25, 75, 300, 'Experience more - 3X points on movies and events'),
(6, 'Grocery Smart', 'Grocery', 10, 30, 120, '2X points on groceries - save on essentials'),
(7, 'Style & Fashion Pass', 'Retail', 18, 50, 250, 'Fashion-forward rewards - 2.5X points at top retailers');