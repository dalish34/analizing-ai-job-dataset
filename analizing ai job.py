import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv('ai_job_dataset.csv')

salary = df['salary_usd']
# average salary by experience
# Executive level earns on average $124.590 more than Entry level
exp_map = {'EN': 'Entry', 'MI': 'Mid', 'SE': 'Senior', 'EX': 'Executive'}
df['experience_level'] = df['experience_level'].replace(exp_map)
exp = df.groupby('experience_level')['salary_usd'].mean()
exp.plot(kind='barh')
plt.title('Average salary by experience')
plt.xlabel('Salary in USD')
plt.ylabel('Experience level')
plt.show()
#top 10 most demanding
# Python is the most in-demand skill appearing in 7.43% of jobs
skills = df['required_skills'].str.split(', ').explode()
skills.value_counts().head(10).plot(kind='barh')
plt.title('Top 10 demanding skill')
plt.ylabel('Skills')
plt.xlabel('Total')
plt.show()
# Salary distribution by remote ratio
# 100% remote ratio earn $1797 more than 0% ratio
salary = df.groupby('remote_ratio')['salary_usd'].median()
salary.plot(kind='barh')
plt.title('Salary distribution by remote ratio')
plt.xlabel('Salary in USD')
plt.ylabel('Remote ratio in " % "')
plt.show()
# Top 5 hiring countries
# Germany is the top country to hire, appearing 5.43% of countries that hiring
countries = df.value_counts('company_location').head(5)
countries.plot(kind='barh')
plt.title('Top 5 hiring country')
plt.xlabel('Total')
plt.ylabel('Country')
plt.show()
# Average salary by company size
# Large company got $28.175 on average more than Small company
comp_avg = df.groupby('company_size')['salary_usd'].mean()
comp_avg.plot(kind='barh')
plt.title('Average salary by company size')
plt.xlabel('Salary in USD')
plt.ylabel('Company Size (Small, Medium, Large)')
plt.show()

def statistics_summary(order):
    mean = order.mean()
    std = order.std()
    print(f'Mean: {mean:.2f}')
    print(f'Std: {std:.2f}')
    print(f'68% of salaries fall between: {mean-std:.2f} and {mean+std:.2f}')
    print(f'95% of salaries fall between: {mean-2*std:.2f} and {mean+2*std:.2f}')
    
    # z-scores
    df['salary_zscore'] = (df['salary_usd'] - mean) / std
    outliers = df[df['salary_zscore'].abs() > 2]
    print(f'Outliers (beyond 2 std): {len(outliers)} jobs')

statistics_summary(salary)

df['salary_usd'].hist(bins=50)
plt.title('Salary Distribution')
plt.show()