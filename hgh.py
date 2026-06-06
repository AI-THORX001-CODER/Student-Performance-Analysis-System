import pandas as pd # type: ignore

df = pd.read_csv("students.csv") # type: ignore
df.dropna(inplace =True)

df["result"]=df["Marks"]. apply (
    lambda X :"PASS" if X>=40 else "fail"
)
 
Subject_avg =df.groupby("Subject")["Marks"].mean()

print("Subject_wise Average ")
print(Subject_avg)

Topper = df.sort_values("Marks",ascending= False)

print (Topper[["Name","Marks"]]. head(5))

# Pass/Fail Summary
print("\nPass/Fail Count")
print(df["result"].value_counts())


df.to_csv("students.report csv",index=False)

print("\nReport Exported Successfully!")
