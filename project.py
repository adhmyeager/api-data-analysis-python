import requests
import pandas as pd
import numpy as np
import json
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("=" * 80)
print("DATA EXPLORATION AND ANALYSIS PROJECT")
print("=" * 80)

# 1. LOAD DATA FROM API :)



print("\n[STEP 1] Loading data from API...")
url = "https://dummyjson.com/users?limit=100"
try:
    response = requests.get(url)
    data = response.json()

    # Extract users list
    users_list = data.get('users', [])
    df = pd.DataFrame(users_list)
    print(f"✓ Successfully loaded {len(df)} users from API")
except Exception as e:
    print(f"✗ Error loading data: {e}")
    exit()

# 2. BASIC DATA EXPLORATION ;)




print("\n" + "=" * 80)
print("[STEP 2] BASIC DATA EXPLORATION")
print("=" * 80)

print(f"\n📊 DataFrame Shape: {df.shape} (rows, columns)")
print(f"\n📋 Column Names ({len(df.columns)} columns):")
print(df.columns.tolist())

print("\n🔍 Data Types:")
print(df.dtypes)

print("\n❌ Missing Values per Column:")
missing = df.isnull().sum()
print(missing[missing > 0] if missing.sum() > 0 else "No missing values!")




# Check duplicates on numeric/string columns only
try:
    # Select only hashable columns (exclude dict-like columns)
    numeric_string_cols = df.select_dtypes(include=['int64', 'float64', 'object']).columns
    df_temp = df[numeric_string_cols].copy()
    # Filter out columns with dict values
    df_temp = df_temp[[col for col in df_temp.columns if not df_temp[col].apply(lambda x: isinstance(x, dict)).any()]]
    print(f"\n🔄 Duplicate Rows: {df_temp.duplicated().sum()}")
except Exception as e:
    print(f"\n🔄 Duplicate Rows: Unable to compute (contains nested data)")

print("\n📈 Summary Statistics for Numeric Columns:")




# Only describe numeric columns
numeric_df = df.select_dtypes(include=[np.number])
print(numeric_df.describe())




# 3. DATA CLEANING / PREPARATION :)





print("\n" + "=" * 80)
print("[STEP 3] DATA CLEANING & PREPARATION")
print("=" * 80)


# Extract country from address nested column
if 'address' in df.columns:
    print("\n🗺️  Extracting country from address...")
    try:
        df['country'] = df['address'].apply(lambda x: x.get('country') if isinstance(x, dict) else None)
        print("✓ Country extracted successfully")
    except Exception as e:
        print(f"✗ Error extracting country: {e}")




# Extract city from address
if 'address' in df.columns:
    print("🏙️  Extracting city from address...")
    try:
        df['city'] = df['address'].apply(lambda x: x.get('city') if isinstance(x, dict) else None)
        print("✓ City extracted successfully")
    except Exception as e:
        print(f"✗ Error extracting city: {e}")



# Check for missing values in important numeric columns
print("\n📋 Missing values in key numeric columns:")
key_cols = ['age', 'height', 'weight']
for col in key_cols:
    if col in df.columns:
        missing_count = df[col].isnull().sum()
        print(f"  {col}: {missing_count} missing values")

        # Fill missing values with median
        if missing_count > 0:
            median_val = df[col].median()
            df[col].fillna(median_val, inplace=True)
            print(f"    ✓ Filled with median: {median_val}")





# Ensure numeric columns are properly typed
for col in ['age', 'height', 'weight']:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

print("\n✓ Data cleaning complete!")






# 4. ANALYSIS & INSIGHTS ')


print("\n" + "=" * 80)
print("[STEP 4] ANALYSIS & INSIGHTS")
print("=" * 80)

# 1. Average age
if 'age' in df.columns:
    avg_age = df['age'].mean()
    print(f"\n1️⃣  AVERAGE AGE OF USERS: {avg_age:.2f} years")


# 2. Average age by gender
if 'gender' in df.columns and 'age' in df.columns:
    print(f"\n2️⃣  AVERAGE AGE BY GENDER:")
    avg_by_gender = df.groupby('gender')['age'].mean()
    for gender, avg in avg_by_gender.items():
        print(f"    {gender}: {avg:.2f} years")


# 3. Number of users per gender
if 'gender' in df.columns:
    print(f"\n3️⃣  NUMBER OF USERS PER GENDER:")
    gender_counts = df['gender'].value_counts()
    for gender, count in gender_counts.items():
        percentage = (count / len(df)) * 100
        print(f"    {gender}: {count} users ({percentage:.1f}%)")


# 4. Top 10 cities with most users
if 'city' in df.columns:
    print(f"\n4️⃣  TOP 10 CITIES WITH MOST USERS:")
    top_cities = df['city'].value_counts().head(10)
    for rank, (city, count) in enumerate(top_cities.items(), 1):
        print(f"    {rank}. {city}: {count} users")


# 5. Average height and weight
if 'height' in df.columns and 'weight' in df.columns:
    avg_height = df['height'].mean()
    avg_weight = df['weight'].mean()
    print(f"\n5️⃣  OVERALL AVERAGE HEIGHT & WEIGHT:")
    print(f"    Average Height: {avg_height:.2f} cm")
    print(f"    Average Weight: {avg_weight:.2f} kg")


# 6. Relationship between age and height/weight
if 'age' in df.columns and 'height' in df.columns:
    corr_age_height = df['age'].corr(df['height'])
    print(f"\n6️⃣  CORRELATION ANALYSIS:")
    print(f"    Age vs Height correlation: {corr_age_height:.4f}")


if 'age' in df.columns and 'weight' in df.columns:
    corr_age_weight = df['age'].corr(df['weight'])
    print(f"    Age vs Weight correlation: {corr_age_weight:.4f}")


# Value counts for important categorical columns
print(f"\n📊 VALUE COUNTS FOR CATEGORICAL COLUMNS:")
categorical_cols = ['gender', 'bloodGroup', 'eyeColor', 'role']
if 'country' in df.columns:
    categorical_cols.append('country')


for col in categorical_cols:
    if col in df.columns:
        try:
            print(f"\n  {col}:")
            value_counts = df[col].value_counts().head(5)
            for val, count in value_counts.items():
                print(f"    {val}: {count}")
        except Exception as e:
            print(f"  {col}: Unable to process")





# 5. VISUALIZATIONS :0


print("\n" + "=" * 80)
print("[STEP 5] CREATING VISUALIZATIONS")
print("=" * 80)

try:
    # Create a figure with subplots
    fig = plt.figure(figsize=(20, 15))

    # Plot 1: Distribution of Age
    ax1 = plt.subplot(3, 2, 1)
    df['age'].hist(bins=20, color='steelblue', edgecolor='black', ax=ax1)
    ax1.set_title('Distribution of Age', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Age (years)')
    ax1.set_ylabel('Number of Users')
    ax1.axvline(df['age'].mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {df["age"].mean():.1f}')
    ax1.legend()

    # Plot 2: Average Age by Gender
    ax2 = plt.subplot(3, 2, 2)
    if 'gender' in df.columns and 'age' in df.columns:
        avg_age_gender = df.groupby('gender')['age'].mean()
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
        bars = ax2.bar(avg_age_gender.index, avg_age_gender.values, color=colors[:len(avg_age_gender)], edgecolor='black')
        ax2.set_title('Average Age by Gender', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Gender')
        ax2.set_ylabel('Average Age (years)')
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}', ha='center', va='bottom', fontweight='bold')

    # Plot 3: User Count by Gender
    ax3 = plt.subplot(3, 2, 3)
    if 'gender' in df.columns:
        gender_counts = df['gender'].value_counts()
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
        wedges, texts, autotexts = ax3.pie(gender_counts.values, labels=gender_counts.index,
                                             autopct='%1.1f%%', colors=colors[:len(gender_counts)],
                                             startangle=90, textprops={'fontweight': 'bold'})
        ax3.set_title('Distribution of Users by Gender', fontsize=14, fontweight='bold')

    # Plot 4: Top 10 Cities
    ax4 = plt.subplot(3, 2, 4)
    if 'city' in df.columns:
        top_cities = df['city'].value_counts().head(10)
        bars = ax4.barh(range(len(top_cities)), top_cities.values, color='#95E1D3', edgecolor='black')
        ax4.set_yticks(range(len(top_cities)))
        ax4.set_yticklabels(top_cities.index)
        ax4.set_title('Top 10 Cities with Most Users', fontsize=14, fontweight='bold')
        ax4.set_xlabel('Number of Users')
        ax4.invert_yaxis()
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax4.text(width, bar.get_y() + bar.get_height()/2.,
                    f'{int(width)}', ha='left', va='center', fontweight='bold')



    # Plot 5: Age vs Height Scatter Plot with Regression Line
    ax5 = plt.subplot(3, 2, 5)
    if 'age' in df.columns and 'height' in df.columns:
        ax5.scatter(df['age'], df['height'], alpha=0.6, color='steelblue', s=50, edgecolor='black')
        # Add trend line
        z = np.polyfit(df['age'].dropna(), df['height'].dropna(), 1)
        p = np.poly1d(z)
        ax5.plot(df['age'].sort_values(), p(df['age'].sort_values()), "r--", linewidth=2, label='Trend Line')
        ax5.set_title('Age vs Height', fontsize=14, fontweight='bold')
        ax5.set_xlabel('Age (years)')
        ax5.set_ylabel('Height (cm)')
        corr = df['age'].corr(df['height'])
        ax5.text(0.05, 0.95, f'Correlation: {corr:.3f}', transform=ax5.transAxes,
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
                fontweight='bold')
        ax5.legend()

    # Plot 6: Age vs Weight Scatter Plot with Regression Line
    ax6 = plt.subplot(3, 2, 6)
    if 'age' in df.columns and 'weight' in df.columns:
        ax6.scatter(df['age'], df['weight'], alpha=0.6, color='coral', s=50, edgecolor='black')
        # Add trend line
        z = np.polyfit(df['age'].dropna(), df['weight'].dropna(), 1)
        p = np.poly1d(z)
        ax6.plot(df['age'].sort_values(), p(df['age'].sort_values()), "b--", linewidth=2, label='Trend Line')
        ax6.set_title('Age vs Weight', fontsize=14, fontweight='bold')
        ax6.set_xlabel('Age (years)')
        ax6.set_ylabel('Weight (kg)')
        corr = df['age'].corr(df['weight'])
        ax6.text(0.05, 0.95, f'Correlation: {corr:.3f}', transform=ax6.transAxes,
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5),
                fontweight='bold')
        ax6.legend()

    plt.tight_layout()
    plt.savefig('analysis_visualizations.png', dpi=300, bbox_inches='tight')
    print("\n✓ Visualizations saved to '/tmp/analysis_visualizations.png'")

    # Additional relationship visualization
    fig2, axes = plt.subplots(1, 2, figsize=(16, 5))

    # Plot 7: Heatmap - Height vs Weight by Gender
    if 'gender' in df.columns and 'height' in df.columns and 'weight' in df.columns:
        ax_hm1 = axes[0]
        # Create a pivot table
        height_weight_by_gender = df.groupby('gender')[['height', 'weight']].mean()
        sns.heatmap(height_weight_by_gender.T, annot=True, fmt='.1f', cmap='YlOrRd', ax=ax_hm1,
                    cbar_kws={'label': 'Value'}, linewidths=2, linecolor='black')
        ax_hm1.set_title('Average Height and Weight by Gender', fontsize=14, fontweight='bold')
        ax_hm1.set_ylabel('Measurements')


    # Plot 8: Distribution of Height and Weight
    ax_dist = axes[1]
    if 'height' in df.columns and 'weight' in df.columns:
        # Normalize for comparison
        height_norm = (df['height'] - df['height'].min()) / (df['height'].max() - df['height'].min())
        weight_norm = (df['weight'] - df['weight'].min()) / (df['weight'].max() - df['weight'].min())

        ax_dist.hist([height_norm, weight_norm], bins=20, label=['Height (normalized)', 'Weight (normalized)'],
                     color=['steelblue', 'coral'], alpha=0.7, edgecolor='black')
        ax_dist.set_title('Distribution of Height vs Weight (Normalized)', fontsize=14, fontweight='bold')
        ax_dist.set_xlabel('Normalized Value')
        ax_dist.set_ylabel('Frequency')
        ax_dist.legend()

    plt.tight_layout()
    plt.savefig('/tmp/additional_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Additional visualizations saved to '/tmp/additional_analysis.png'")

except Exception as e:
    print(f"✗ Error creating visualizations: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)
print("✅ ANALYSIS COMPLETE!")
print("=" * 80)
print("\n📊 Generated Visualizations:")
print("  1. Distribution of Age")
print("  2. Average Age by Gender")
print("  3. Distribution of Users by Gender (Pie Chart)")
print("  4. Top 10 Cities with Most Users")
print("  5. Age vs Height (Scatter Plot with Trend Line)")
print("  6. Age vs Weight (Scatter Plot with Trend Line)")
print("  7. Height vs Weight by Gender (Heatmap)")
print("  8. Height vs Weight Distribution Comparison")

# Display sample of cleaned data
print("\n📋 Sample of Cleaned Data (first 5 rows):")
display_cols = ['id', 'firstName', 'lastName', 'age', 'gender', 'height', 'weight', 'bloodGroup']
if 'country' in df.columns:
    display_cols.append('country')
if 'city' in df.columns:
    display_cols.append('city')
print(df[display_cols].head())

print("\n" + "=" * 80)
print("All files saved in /tmp/")
print("=" * 80)



# this for the excel sheet after cleaning also :)
df.to_excel("cleaned_users_data.xlsx", index=False)

#this also the CSV file ;)
df.to_csv("cleaned_users_data.csv", index=False)
