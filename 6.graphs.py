import matplotlib.pyplot as mp
subjects=["science","engg","sports"]
marks=[100,96,99]
mp.title("Marks")
mp.xlabel("Subjects")
mp.ylabel("Marks")
##mp.bar(subjects,marks,color="red")
mp.barh(subjects,marks)
mp.show()
