import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
id = np.array([1,2,3,4,5,6,7,8,9,10])
names = np.array(['Ali', 'Ahmed', 'Sara', 'Ayesha','Alia', 'Ahmed khan', 'Sara Ali', 'Ayesha Tanveer','Sariaa Ali', 'Ayesha Khan'])
classname = np.array(['9th','10th','11th',None,'11th','10th','12th',None,'12th','11th'])
gender = np.array(['male','male','female','female','female','male','female','female','female',None])
maths = np.array([80, 90, 70, 95,83, None, 75, 94,32,42])
english = np.array([75, 85,None, 60,87, 30, 50, 95,44,77])
attendance = np.array([90, 95, 80, 100,80, 90, 70, 95,None,42])

df = pd.DataFrame({

  'id' :id,
  'Name': names,
  'classes':classname,
  'Gender':gender,
  'mathmarks':maths,
  'English':english,
  'Attendance':attendance

})
#print(df)
#print(df.isna().sum())
df['classes']= df['classes'].fillna('unknonw')
#print(df)
df['Gender'] = df['Gender'].fillna('unknonw')
df['mathmarks'] = df['mathmarks'].fillna(df['mathmarks'].mean())
df['English'] = df['English'].fillna(df['English'].mean())
df['Attedance'] = df['Attendance'].fillna(33)
df['Total marks'] = df['mathmarks']+df['English']
df['Average marks'] = df['Total marks']/2
#df['pass'] = df['Average marks']>50
#df['fail'] = df['Average marks']<50
df['Result'] = df['Average marks'].apply(lambda x : 'pass'if x>=50 else 'fail')
def grade (marks):
    if marks >=80:
        return "A"
    elif marks >=60:
        return "B"
    elif marks >=50:
        return "C"
    else:
        return "F"

df['grade'] = df['Average marks'].apply(grade)    

#print(df)
#print(df.groupby('classes')['Average marks'].mean())
#print(df.groupby('Gender')['Average marks'].mean())
#print(df.groupby('Result')['Average marks'].mean())
#df  = df.sort_values('Average marks', ascending = False).head(5)
#print(df)
df = df.sort_values('Average marks', ascending= False)
print(df.groupby('Attendance')['Average marks'].mean())

fig,ax = plt.subplots(2,2,figsize =(10,8))
bargraph = df.groupby('classes')['Average marks'].mean()

ax[0,0].bar(bargraph.index, bargraph.values, color = 'green')
ax[0,0].set_title("class wise Average")
ax[0,0].set_xlabel("Classes")
ax[0,0].set_ylabel('average Marks')

#plt.bar(bargraph.index,bargraph.values, color = 'green')
#plt.title("class wise average")
#plt.ylabel("Average marks")
#plt.show()
passgraph  = df['Result'].value_counts()
ax[0,1].pie(passgraph.values, labels=passgraph.index, colors=['blue','red'])
ax[0,1].set_title('pass vs fail')

#plt.show()
#plt.show()
classattdace = df.groupby('Attendance')['Average marks'].mean()
ax[1,0].scatter(classattdace.values, classattdace.index, color='red')
ax[1,0].set_title("class attendance")
ax[1,0].set_xlabel("Attendance")
ax[1,0].set_ylabel('Percentage')


gradegraph =df['grade'].value_counts()
plt.hist(df['Average marks'], bins=5 ,color='blue')
plt.title('grah for grade')
plt.xlabel("grade")
plt.ylabel('marks')
plt.tight_layout()
plt.show()


