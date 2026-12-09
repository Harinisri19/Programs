# Write your MySQL query statement below
SELECT emp.name AS name, Bonus.bonus AS bonus
FROM Employee emp
LEFT JOIN Bonus 
  ON emp.empId = Bonus.empId
WHERE Bonus.bonus < 1000 
   OR Bonus.bonus IS NULL;



-- Synced seamlessly with LeetHub Pro
-- Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
-- Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna