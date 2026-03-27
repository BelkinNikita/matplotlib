import matplotlib.pyplot as plt
import numpy as np
# using matplotlib.pyplot as plt is a recommended convention

# Sample data
x = np.arange(0, 10)
y = x**2

# Properties
plt.plot(x)                   # simple plot
plt.title("123")              # set title in window
plt.xlabel("X axis")          # x axis label
plt.ylabel("Y axis")          # y axis label
plt.legend(["line"])          # set a name in right top button
plt.grid(True)                # set gridded
plt.xlim(0,5)                 # x axis size
plt.ylim(0,40)                # y axis size
plt.style.use('bmh')          # One of the styles: default ggplot seaborn-v0_8 classic bmh dark_background fast fivethirtyeight grayscale Solarize_Light2 tableau-colorblind10
plt.savefig("plot.png")       # saves a fig in the path of the project
plt.annotate("point",(3,25))  # creates a point
plt.text(2,10,"hello")        # creates text in right bottom
plt.fill_between(x,y)         # fills a graph
plt.show() ; plt.clf()

# Types of Plots
fig, ax = plt.subplots(2, 4) #create a subplots table 2 columns 4 rows
ax[0,0].plot(x, y) ; ax[0,0].set_title("plot") ;                   
ax[1,0].scatter(x, y) ; ax[1,0].set_title("scatter")  
ax[0,1].bar(x, y) ; ax[0,1].set_title("bar") ;                       
ax[1,1].hist(x, y) ; ax[1,1].set_title("hist")  
x = np.array([35, 25, 25, 15]) ; y = ["one",  "two",  "three",  "four"]     
ax[1,2].pie(x, labels=y) ; ax[1,2].set_title("pie") ; y = x**2
ax[0,2].boxplot(x) ;  ax[0,2].set_title("boxplot") ;
ax[0,3].imshow([[1,2],[1,3]]) ; ax[0,3].set_title("imshow") ; 
plt.show() ;   plt.clf()

plt.figure()  # empty window
plt.show() ; plt.clf()