# Study Hours vs. GPA

## Dataset
Hashemite Technical University student academic records across departments that contain student performance dataset with weekly study hours and cumulative GPA for ~2,000 undergraduate students.

## Finding
More studying students tend to have higher GPAs. The regression line indicates an obvious positive association: one-unit increase in Study hrs/wk from 1 to 30 is associated with a rise in GPA of about 2.1 → 3.6. That said, there are exceptions — a few students manage to pull off a 3.3+ GPA while studying under 10 hours a week, implying that how you study is just as important as how much time you spend doing it.

## Why It Matters
Decisions about time management have an immediate effect on student success. The effect is that students and advisors can see that effort is performance correlated, but that smart studying can make up for fewer hours— a subtlety that would be lost in a normal-averages-only summary. 

## How to Run
```
pip install matplotlib pandas seaborn
python generate_chart.py
```