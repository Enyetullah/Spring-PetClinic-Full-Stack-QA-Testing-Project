-- Spring PetClinic Phase 3 Database Validation Queries

SELECT 1 AS connection_test;

SELECT * FROM owners;

SELECT *
FROM owners
WHERE first_name = 'Postman'
   OR first_name = 'Alex'
   OR last_name = 'Tester'
   OR last_name = 'Carter';

SELECT id, first_name, last_name, address, city, telephone
FROM owners
WHERE city LIKE '%Updated%'
   OR last_name IN ('Davis', 'Betty');

SELECT * FROM pets;

SELECT *
FROM pets
WHERE name LIKE '%PostmanPet%'
   OR name LIKE '%Max%';

SELECT
    p.id AS pet_id,
    p.name AS pet_name,
    p.owner_id,
    o.first_name AS owner_first_name,
    o.last_name AS owner_last_name
FROM pets p
JOIN owners o ON p.owner_id = o.id
WHERE p.name LIKE '%PostmanPet%'
   OR p.name LIKE '%Max%';

SELECT id, name, birth_date, type_id, owner_id
FROM pets
WHERE name LIKE '%Updated%'
   OR name LIKE '%Maximus%';

SELECT * FROM visits;

SELECT *
FROM visits
WHERE description LIKE '%wellness%'
   OR description LIKE '%Postman%';

SELECT
    v.id AS visit_id,
    v.visit_date,
    v.description,
    v.pet_id,
    p.name AS pet_name
FROM visits v
JOIN pets p ON v.pet_id = p.id
WHERE v.description LIKE '%wellness%'
   OR v.description LIKE '%Postman%';

SELECT * FROM types;
SELECT * FROM vets;
SELECT * FROM specialties;

SELECT
    vs.vet_id,
    v.first_name,
    v.last_name,
    vs.specialty_id,
    s.name AS specialty_name
FROM vet_specialties vs
JOIN vets v ON vs.vet_id = v.id
JOIN specialties s ON vs.specialty_id = s.id;

SELECT
    u.username,
    u.enabled,
    r.role
FROM users u
JOIN roles r ON u.username = r.username;

SELECT p.*
FROM pets p
LEFT JOIN owners o ON p.owner_id = o.id
WHERE o.id IS NULL;

SELECT v.*
FROM visits v
LEFT JOIN pets p ON v.pet_id = p.id
WHERE p.id IS NULL;
