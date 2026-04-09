import matplotlib.pyplot as plt  
import pandas as pd  
import seaborn as sns 

df = pd.read_csv(r'data\student_performance.csv')

fig, ax = plt.subplots(figsize=(10, 7))

# Plotting the main data
sns.regplot(x=df['study_hours_weekly'], y=df['gpa'], 
            scatter_kws={'alpha':0.3, 's':15}, 
            line_kws={'color':'red', 'linewidth': 3}) 

sns.set_palette("colorblind")

# 1. Identify the specific points
max_gpa_point = df.loc[df['gpa'].idxmax()]
min_study_point = df.loc[df['study_hours_weekly'].idxmin()]

# For the "unusual" point: filter for low study hours (<10) and high GPA (>3.5)
# We'll pick the one with the highest GPA in that subset
efficient_student = df[df['study_hours_weekly'] < 10].sort_values(by='gpa', ascending=False).iloc[0]

# 2. Add Annotations
# Max GPA
ax.annotate(f"Max GPA: {max_gpa_point['gpa']}", 
            xy=(max_gpa_point['study_hours_weekly'], max_gpa_point['gpa']),
            xytext=(max_gpa_point['study_hours_weekly']+2, max_gpa_point['gpa']),
            arrowprops=dict(facecolor='black', arrowstyle='->'))

# Min Study Hours
ax.annotate(f"Min Study: {min_study_point['study_hours_weekly']} hr", 
            xy=(min_study_point['study_hours_weekly'], min_study_point['gpa']),
            xytext=(min_study_point['study_hours_weekly'], min_study_point['gpa']-0.5),
            arrowprops=dict(facecolor='black', arrowstyle='->'))

# The "Efficient" Outlier
ax.annotate("High GPA / Low Study", 
            xy=(efficient_student['study_hours_weekly'], efficient_student['gpa']),
            xytext=(efficient_student['study_hours_weekly']-5, efficient_student['gpa']+0.3),
            arrowprops=dict(facecolor='green', arrowstyle='->'),
            color='darkgreen', weight='bold')

ax.set_title('Students Who Study More Tend to Have Higher GPAs', fontsize=14)
ax.set_xlabel('Study Hours per Week')
ax.set_ylabel('GPA')

plt.tight_layout()
fig.savefig('contributions/chart.png', dpi=150, bbox_inches='tight')
plt.show()