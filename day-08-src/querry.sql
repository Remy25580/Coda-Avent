SELECT c.first_name AS Prénom, c.last_name AS Nom, b.nice_score AS Gentillesse, ci.lon AS Longitude, ci.lat AS Lattitude
FROM children AS c
JOIN behavior AS b ON b.child_id = c.id
JOIN households ON households.id = c.household_id
JOIN cities AS ci ON ci.id = households.city_id
ORDER BY b.nice_score DESC
LIMIT 3;