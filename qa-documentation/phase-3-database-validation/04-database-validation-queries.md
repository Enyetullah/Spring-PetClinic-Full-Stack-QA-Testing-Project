# Phase 3 Database Validation Queries - Spring PetClinic

## Query 1 - Confirm Database Connection

```sql
SELECT 1 AS connection_test;
```

## Query 2 - View Owners

```sql
SELECT * FROM owners;
```

## Query 3 - Find Created Owner

```sql
SELECT *
FROM owners
WHERE first_name = 'Postman'
   OR first_name = 'Alex'
   OR last_name = 'Tester'
   OR last_name = 'Carter';
```

## Query 4 - Verify Updated Owner Data

```sql
SELECT id, first_name, last_name, address, city, telephone
FROM owners
WHERE city LIKE '%Updated%'
   OR last_name IN ('Tester', 'Carter');
```

## Query 5 - View Pets

```sql
SELECT * FROM pets;
```

## Query 6 - Find Created Pet

```sql
SELECT *
FROM pets
WHERE name LIKE '%PostmanPet%'
   OR name LIKE '%Max%';
```

## Query 7 - Verify Pet and Owner Relationship

```sql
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
```

## Query 8 - Verify Updated Pet Data

```sql
SELECT id, name, birth_date, type_id, owner_id
FROM pets
WHERE name LIKE '%Updated%'
   OR name LIKE '%Maximus%';
```

## Query 9 - View Visits

```sql
SELECT * FROM visits;
```

## Query 10 - Find Created Visit

```sql
SELECT *
FROM visits
WHERE description LIKE '%wellness%'
   OR description LIKE '%Postman%';
```

## Query 11 - Verify Visit and Pet Relationship

```sql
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
```

## Query 12 - View Pet Types

```sql
SELECT * FROM types;
```

## Query 13 - View Veterinarians

```sql
SELECT * FROM vets;
```

## Query 14 - View Specialties

```sql
SELECT * FROM specialties;
```

## Query 15 - Verify Vet-Specialty Relationships

```sql
SELECT
    vs.vet_id,
    v.first_name,
    v.last_name,
    vs.specialty_id,
    s.name AS specialty_name
FROM vet_specialties vs
JOIN vets v ON vs.vet_id = v.id
JOIN specialties s ON vs.specialty_id = s.id;
```

## Query 16 - Verify Users and Roles

```sql
SELECT
    u.username,
    u.enabled,
    r.role
FROM users u
JOIN roles r ON u.username = r.username;
```

## Query 17 - Check for Orphan Pets Without Owners

```sql
SELECT p.*
FROM pets p
LEFT JOIN owners o ON p.owner_id = o.id
WHERE o.id IS NULL;
```

Expected result: `0 rows`

## Query 18 - Check for Orphan Visits Without Pets

```sql
SELECT v.*
FROM visits v
LEFT JOIN pets p ON v.pet_id = p.id
WHERE p.id IS NULL;
```

Expected result: `0 rows`
