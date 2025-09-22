import pandas as pd
import numpy as np

# --- Global Constants ---
FILE_PATH = "C:\\Users\\mavs2\\Downloads\\python\\netflix_titles.csv" # Updated file path
ALLOWED_COUNTRIES = [
    "United States", "United Kingdom", "South Korea",
    "Japan", "China", "Other"
]
TARGET_GENRES = [
    "Drama", "Comedy", "Horror", "Action & Adventure",
    "Thriller", "Sci-Fi & Fantasy", "Children & Family"
]

# --- Helper Functions ---

def clean_country_column(country_series):
    """
    Cleans the 'Country' column based on specified rules.
    If an entry contains multiple countries, it checks for allowed countries.
    If no allowed country is found or it's not a single allowed country, it defaults to 'Other'.
    """
    cleaned_countries = []
    for entry in country_series:
        if pd.isna(entry):
            cleaned_countries.append(np.nan) # Keep NaN for now, will be dropped in 2.4
            continue

        countries_in_entry = [c.strip() for c in str(entry).split(',')]
        found_allowed = False
        final_country = ""

        # Check if any part of the entry is an allowed country
        for allowed in ALLOWED_COUNTRIES[:-1]: # Exclude 'Other' from direct check
            if allowed in countries_in_entry:
                final_country = allowed
                found_allowed = True
                break
            # Also check if an allowed country is a substring of a country in the entry
            # e.g., "United States of America" should map to "United States"
            if any(allowed in c for c in countries_in_entry):
                final_country = allowed
                found_allowed = True
                break

        if found_allowed:
            cleaned_countries.append(final_country)
        else:
            cleaned_countries.append("Other")
    return pd.Series(cleaned_countries, index=country_series.index)


def display_titles_by_actor(dataframe, actor_name):
    """
    Displays all movies or TV shows featuring a specified actor/actress.

    Args:
        dataframe (pd.DataFrame): The DataFrame containing Netflix titles.
        actor_name (str): The name of the actor/actress to search for.
    """
    print(f"\n--- Titles featuring '{actor_name}' ---")
    # Ensure 'Cast' column is string type and handle NaNs
    filtered_titles = dataframe[dataframe['Cast'].fillna('').str.contains(actor_name, case=False, na=False)]

    if not filtered_titles.empty:
        for index, row in filtered_titles.iterrows():
            print(f"  - {row['Title']} ({row['Type']}) - Cast: {row['Cast']}")
    else:
        print(f"  No titles found featuring '{actor_name}'.")
    print("------------------------------------------")


def display_titles_by_keyword(dataframe, keyword):
    """
    Displays all titles (movies/TV shows) that include a specified keyword in their title.

    Args:
        dataframe (pd.DataFrame): The DataFrame containing Netflix titles.
        keyword (str): The keyword to search for in titles.
    """
    print(f"\n--- Titles containing keyword: '{keyword}' ---")
    # Ensure 'Title' column is string type
    filtered_titles = dataframe[dataframe['Title'].str.contains(keyword, case=False, na=False)]

    if not filtered_titles.empty:
        for index, row in filtered_titles.iterrows():
            print(f"  - {row['Title']} ({row['Type']})")
    else:
        print(f"  No titles found containing '{keyword}'.")
    print("---------------------------------------------")


# --- Main Data Wrangling and Analysis ---
if __name__ == "__main__":
    print("✨ Starting Netflix Data Wrangling Project! 🎬\n")

    # 2.1 Load the dataset into a DataFrame and present the first 10 rows.
    # Additionally, provide a summary of the dataset by reporting its dimensions.
    print("## 2.1 Load Dataset and Summarize Dimensions ##")
    try:
        # Corrected: Changed sep=',' to sep=';' to correctly parse the semicolon-delimited CSV
        df = pd.read_csv(FILE_PATH, sep=';', quotechar='"', on_bad_lines='skip')
        print("Dataset loaded successfully.")
        print("\nFirst 10 rows of the dataset:")
        print(df.head(10))
        print(f"\nDataset dimensions (rows, columns): {df.shape}")
    except FileNotFoundError:
        print(f"❌ Error: The file '{FILE_PATH}' was not found. Please ensure the path is correct and the file exists.")
        exit() # Exit if the file isn't found
    except Exception as e:
        print(f"❌ An unexpected error occurred while loading the dataset: {e}")
        exit() # Exit on other loading errors
    print("\n" + "="*80 + "\n")

    # 2.2 Rename all the columns of the data frame to fit the following naming convention:
    # The first letter of each word in the column name must be capitalized.
    # Each word must be separated by a space. E.g: "show_id" changes to "Show Id".
    print("## 2.2 Rename Columns ##")
    original_columns = df.columns.tolist()
    new_columns = []
    for col in original_columns:
        # Replace underscores with spaces, then title case each word
        new_col = ' '.join([word.capitalize() for word in col.split('_')])
        new_columns.append(new_col)
    df.columns = new_columns
    print("Columns renamed successfully.")
    print("\nNew column names:")
    print(df.columns.tolist())
    print("\n" + "="*80 + "\n")

    # 2.3 Set the show ID as the dataframe index.
    print("## 2.3 Set 'Show Id' as DataFrame Index ##")
    if 'Show Id' in df.columns:
        df.set_index('Show Id', inplace=True)
        print(" 'Show Id' column set as DataFrame index.")
        print("\nFirst 5 rows with new index:")
        print(df.head())
    else:
        print(" 'Show Id' column not found or already set as index. Skipping index setting.")
    print("\n" + "="*80 + "\n")

    # 2.4 Identify and remove all rows with empty values and display a count of the rows removed.
    print("## 2.4 Remove Rows with Empty Values ##")
    initial_rows = df.shape[0]
    df.dropna(inplace=True)
    rows_removed = initial_rows - df.shape[0]
    print(f"Successfully removed {rows_removed} rows containing empty values.")
    print(f"New dataset dimensions: {df.shape}")
    print("\n" + "="*80 + "\n")

    # 2.5 The "Country" column should only contain one of the following entries:
    # "United States", "United Kingdom", "South Korea", "Japan", "China", "Other".
    # If an entry under the Country column contains any of the countries listed above,
    # it should be changed to that country's name, i.e. if an entry says,
    # "United States, India, Israel" it should be changed to just "United States".
    # If an entry does not contain any of the country names listed above, it should be changed to "Other".
    print("## 2.5 Clean 'Country' Column ##")
    # Check if 'Country' column exists after dropna and renaming
    if 'Country' in df.columns:
        print(f"Before cleaning, unique countries: {df['Country'].nunique()}")
        df['Country'] = clean_country_column(df['Country'])
        print(" 'Country' column cleaned successfully.")
        print("\nUnique values in 'Country' column after cleaning:")
        print(df['Country'].unique())
    else:
        print(" 'Country' column not found after previous processing steps. Skipping country cleaning.")
    print("\n" + "="*80 + "\n")

    # 2.6 Create new DataFrames for the following genres:
    # Drama, Comedy, Horror, Action and Adventure, Thriller, Sci-Fi and Fantasy, Children and Family
    print("## 2.6 Create DataFrames for Specific Genres ##")
    genre_dfs = {}
    if 'Listed In' in df.columns:
        for genre in TARGET_GENRES:
            # Use .str.contains to handle entries with multiple genres (e.g., "Drama, Action")
            # Ensure 'Listed In' column is string type
            genre_df = df[df['Listed In'].fillna('').str.contains(genre, case=False, na=False)].copy()
            if not genre_df.empty:
                genre_dfs[genre] = genre_df
                print(f" - Created DataFrame for '{genre}' with {len(genre_df)} titles.")
            else:
                print(f" - No titles found for '{genre}'. DataFrame not created.")

        print("\nExample: First 5 titles in 'Drama' genre DataFrame:")
        if "Drama" in genre_dfs and not genre_dfs["Drama"].empty:
            print(genre_dfs["Drama"].head())
        else:
            print("Drama DataFrame was not created or is empty (no titles found).")
    else:
        print(" 'Listed In' column not found. Skipping genre DataFrame creation.")
    print("\n" + "="*80 + "\n")

    # 2.7 In the original dataframe, convert the "Date Added" and "Release Year" columns to DateTime.
    print("## 2.7 Convert 'Date Added' and 'Release Year' to Appropriate Types ##")
    if 'Date Added' in df.columns:
        # Strip whitespace, then convert with explicit format and error handling
        df['Date Added'] = df['Date Added'].str.strip()
        df['Date Added'] = pd.to_datetime(df['Date Added'], format="%B %d, %Y", errors='coerce')
        print(f" 'Date Added' column converted to datetime. Sample: {df['Date Added'].iloc[0]}")
    else:
        print(" 'Date Added' column not found. Skipping conversion.")

    if 'Release Year' in df.columns:
        df['Release Year'] = pd.to_numeric(df['Release Year'], errors='coerce').astype(int)
        print(f" 'Release Year' column ensured as integer. Sample: {df['Release Year'].iloc[0]}")
    else:
        print(" 'Release Year' column not found. Skipping conversion.")

    print("\nData types after conversion:")
    print(df[['Date Added', 'Release Year']].dtypes if 'Date Added' in df.columns and 'Release Year' in df.columns else "Columns not available.")
    print("\n" + "="*80 + "\n")

    # 2.8 Generate a list of all movies and shows that were added onto the platform from 2021 up to now,
    # as well as all the classic movies and shows (those that were released before the year 2000).
    print("## 2.8 Generate Lists of Recent and Classic Titles ##")
    if 'Date Added' in df.columns and 'Release Year' in df.columns:
        # Titles added from 2021 up to now
        recent_titles = df[df['Date Added'].dt.year >= 2021]
        print(f"\nTitles added from 2021 onwards ({len(recent_titles)} titles):")
        for index, row in recent_titles.head(5).iterrows(): # Displaying first 5 as example
            print(f"  - {row['Title']} ({row['Type']}) - Added: {row['Date Added'].strftime('%Y-%m-%d')}")
        if len(recent_titles) > 5:
            print(f"  ...and {len(recent_titles) - 5} more.")

        # Classic titles (released before the year 2000)
        classic_titles = df[df['Release Year'] < 2000]
        print(f"\nClassic titles (released before 2000) ({len(classic_titles)} titles):")
        for index, row in classic_titles.head(5).iterrows(): # Displaying first 5 as example
            print(f"  - {row['Title']} ({row['Type']}) - Released: {row['Release Year']}")
        if len(classic_titles) > 5:
            print(f"  ...and {len(classic_titles) - 5} more.")
    else:
        print(" 'Date Added' or 'Release Year' columns not found. Skipping generation of recent and classic titles.")
    print("\n" + "="*80 + "\n")

    # 2.9 Split all the Movies and TV Shows into their own respective data frame.
    # Edit the name of the Duration column as follows:
    # For Movies: Duration is shown in minutes.
    # For TV Shows: Duration is shown in number of seasons.
    # Change the entries in those columns so that they only show the number of minutes or seasons respectively.
    # Change the column's data type to "integer".
    print("## 2.9 Split Movies and TV Shows, Transform Duration ##")
    if 'Type' in df.columns and 'Duration' in df.columns:
        movies_df = df[df['Type'] == 'Movie'].copy()
        tv_shows_df = df[df['Type'] == 'TV Show'].copy()

        print(f"\nCreated 'Movies' DataFrame with {len(movies_df)} entries.")
        print(f"Created 'TV Shows' DataFrame with {len(tv_shows_df)} entries.")

        # Process Movies Duration
        if not movies_df.empty:
            movies_df['Duration'] = movies_df['Duration'].str.extract('(\d+)').astype(int)
            movies_df.rename(columns={'Duration': 'Duration (minutes)'}, inplace=True)
            print("\n'Movies' DataFrame 'Duration' column processed:")
            print(movies_df[['Title', 'Duration (minutes)']].head())
            print(f"Data type of 'Duration (minutes)': {movies_df['Duration (minutes)'].dtype}")
        else:
            print("\n'Movies' DataFrame is empty, skipping duration processing.")

        # Process TV Shows Duration
        if not tv_shows_df.empty:
            tv_shows_df['Duration'] = tv_shows_df['Duration'].str.extract('(\d+)').astype(int)
            tv_shows_df.rename(columns={'Duration': 'Duration (seasons)'}, inplace=True)
            print("\n'TV Shows' DataFrame 'Duration' column processed:")
            print(tv_shows_df[['Title', 'Duration (seasons)']].head())
            print(f"Data type of 'Duration (seasons)': {tv_shows_df['Duration (seasons)'].dtype}")
        else:
            print("\n'TV Shows' DataFrame is empty, skipping duration processing.")
    else:
        print(" 'Type' or 'Duration' columns not found. Skipping splitting and duration transformation.")
    print("\n" + "="*80 + "\n")

    # 2.10 Create a function that displays all movies or TV shows featuring a specified actor or actress provided by the user.
    print("## 2.10 Function to Display Titles by Actor/Actress (See below for example calls) ##")
    if 'Cast' in df.columns:
        # The function `display_titles_by_actor` is defined at the top.
        # Example usage:
        display_titles_by_actor(df, "Leonardo DiCaprio")
        display_titles_by_actor(df, "Denzel Washington")
        display_titles_by_actor(df, "Ellen DeGeneres") # Example of an actor not in a movie
    else:
        print(" 'Cast' column not found. Skipping actor search examples.")
    print("\n" + "="*80 + "\n")


    # 2.11 Create a function allowing users to look up any movie or TV show by typing in keywords from the title.
    # When users enter their chosen keywords, the function should display all titles that include those words.
    print("## 2.11 Function to Look Up Titles by Keyword (See below for example calls) ##")
    if 'Title' in df.columns:
        # The function `display_titles_by_keyword` is defined at the top.
        # Example usage:
        display_titles_by_keyword(df, "love")
        display_titles_by_keyword(df, "mystery")
        display_titles_by_keyword(df, "space") # Example of a keyword not in a title
    else:
        print(" 'Title' column not found. Skipping keyword search examples.")
    print("\n" + "="*80 + "\n")

    print("✅ Netflix Data Wrangling Project Completed! Enjoy your insights! ✨")
