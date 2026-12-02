## Zomato Exploratory Data Analysis
Exploratory Data Analysis of a Zomato restaurant dataset using Python. The project examines restaurant categories, customer votes, ratings, online ordering, table booking, and approximate cost for two people.
## Project Objectives
- Inspect the dataset structure and summary statistics.
- Prepare rating values and column names for analysis.
- Check for missing values and duplicate records.
- Compare restaurant types by vote count, restaurant count, average rating, and estimated cost.
- Explore the relationship between ratings, votes, and online-ordering availability.
## Tools and Libraries
- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
## Dataset
The CSV dataset contains 148 restaurant records and 7 columns:

| Column | Description |
|---|---|
| Restaurant Name | Restaurant name |
| Online_Order | Online ordering availability |
| Book_Table | Table booking availability |
| Rate | Restaurant rating |
| Votes | Number of customer votes |
| Approx_Cost(For Two People) | Approximate cost for two people |
| Listed_In(Type) | Restaurant category |


The analysis is performed at the restaurant-record level.
## Data Cleaning and Preparation
- Converted ratings from text in x/5 format to numeric values by extracting the value before /.
- Standardized column names to lowercase.
- Renamed approx_cost(for two people) to approx_cost.
- Checked missing values and duplicate rows.
Data quality result: The dataset contains no missing values and no fully duplicated rows. It has 148 records and 7 columns.
## Exploratory Data Analysis
The project investigates these questions using grouped summaries and visualizations:
1. How many customer votes has each restaurant type received?
2. How many restaurants offer table booking?
3. Which five restaurants have the highest number of votes?
4. Is there a relationship between restaurant ratings and customer votes?
5. What is the average rating for each restaurant type?
6. Which restaurant type is most common in the dataset?
7. What ratings do restaurants most commonly receive?
8. Which restaurant type has the highest average cost for two people?
9. Do restaurants offering online ordering have higher ratings?
10. Which restaurant types have more records without online ordering?
## Key Findings
- **Restaurant category**: Dining accounts for 110 of 148 records (74.3%) and has the highest total votes (20,363).
- **Table booking:** Available in 8 records (5.4%); unavailable in 140 (94.6%).
- **Most-voted restaurants:** Empire Restaurant leads with 4,884 votes, followed by Meghana Foods with 4,401. Onesta appears twice among the top five records.
- **Ratings and votes:** They show a moderate positive correlation of approximately 0.49. This association does not imply causation.
- **Average rating by type:** Other has the highest mean rating (3.91), followed by Buffet (3.84), Cafes (3.77), and Dining (3.57).
- **Overall ratings:** The mean is 3.63, the median is 3.7, and the mode is 3.8. Ratings range from 2.6 to 4.6.
- **Approximate cost:** Buffet has the highest average cost for two (671.43), followed by other (668.75), Cafes (545.65), and Dining (357.27).
- **Online ordering and ratings:** Records offering online ordering average 3.86 (median 3.9), compared with 3.49 (median 3.4) for records without it.
- **Online ordering by type:** Dining has 77 records without online ordering and 33 with it.
## Conclusion
Dining is the largest restaurant category in the dataset and receives the highest total number of votes. Buffet has the highest average approximate cost for two, while the other category has the highest mean rating. Table booking is uncommon in this sample, and records offering online ordering have higher average ratings. These findings describe only the 148 records in the supplied dataset and should not be generalized to all Zomato restaurants.

-------------------------
## Author
Vineela Appani
