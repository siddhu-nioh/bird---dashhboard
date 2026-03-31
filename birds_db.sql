SELECT * FROM birds_db.bird_data;
use birds_db;
SELECT COUNT(*) AS total_observations
FROM bird_data;

SELECT COUNT(DISTINCT Common_Name) AS unique_species
FROM bird_data;

SELECT Habitat, COUNT(*) AS count
FROM bird_data
GROUP BY Habitat;

SELECT Common_Name, COUNT(*) AS observations
FROM bird_data
GROUP BY Common_Name
ORDER BY observations DESC
LIMIT 10;

SELECT Habitat, COUNT(DISTINCT Common_Name) AS species_count
FROM bird_data
GROUP BY Habitat;

SELECT Season, COUNT(*) AS total_observations
FROM bird_data
GROUP BY Season
ORDER BY total_observations DESC;

SELECT Hour, COUNT(*) AS activity
FROM bird_data
GROUP BY Hour
ORDER BY activity DESC;

SELECT Habitat, Common_Name, observations
FROM (
    SELECT 
        Habitat,
        Common_Name,
        COUNT(*) AS observations,
        RANK() OVER (PARTITION BY Habitat ORDER BY COUNT(*) DESC) AS rank_num
    FROM bird_data
    GROUP BY Habitat, Common_Name
) ranked
WHERE rank_num <= 3;

SELECT Year, Month, COUNT(*) AS observations
FROM bird_data
GROUP BY Year, Month
ORDER BY Year, Month;

SELECT Habitat, AVG(Temperature) AS avg_temp,
       AVG(Humidity) AS avg_humidity
FROM bird_data
GROUP BY Habitat;

SELECT Observer, COUNT(*) AS observations
FROM bird_data
GROUP BY Observer
ORDER BY observations DESC
LIMIT 10;

SELECT Common_Name, COUNT(*) AS observations
FROM bird_data
WHERE PIF_Watchlist_Status = TRUE
GROUP BY Common_Name
ORDER BY observations DESC;

SELECT Common_Name
FROM bird_data
GROUP BY Common_Name
HAVING COUNT(DISTINCT Habitat) = 2;

SELECT Common_Name, COUNT(*) AS count
FROM bird_data
GROUP BY Common_Name
HAVING count < 5
ORDER BY count;

SELECT Plot_Name, COUNT(*) AS observations
FROM bird_data
GROUP BY Plot_Name
ORDER BY observations DESC
LIMIT 10;

SELECT Flyover_Observed, COUNT(*) AS count
FROM bird_data
GROUP BY Flyover_Observed;

SELECT Distance, COUNT(*) AS count
FROM bird_data
GROUP BY Distance
ORDER BY count DESC;

SELECT Habitat, Season, COUNT(DISTINCT Common_Name) AS species_count
FROM bird_data
GROUP BY Habitat, Season
ORDER BY Habitat, species_count DESC;