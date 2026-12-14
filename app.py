from flask import Flask,render_template
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyBboxPatch
import matplotlib.patches as patches
import seaborn as sns

df=pd.read_csv(r'C:\Users\Rajesh\Sales_data_liveproject5.csv')
df['Order_Date']=pd.to_datetime(df['Order_Date'])

app =Flask(__name__)

def bar_charts():
    #charts 1-Payment Method
    plt.figure()
    payment_colors = ['#4E79A7', '#F28E2B', '#E15759', '#76B7B2', '#59A14F']
    payment = df['Payment_Method'].value_counts()
    plt.pie(payment, labels=payment.index,colors=payment_colors, textprops={'fontsize':9},wedgeprops={'width': 0.3}, autopct='%1.1f%%', pctdistance=0.80,radius=0.7, startangle=90, shadow=True)
    plt.title('Payment Method',fontweight='bold',fontsize=17,color='blue', fontfamily='serif')
    plt.axis('equal')
    plt.margins(y=0.15)
    plt.savefig('static/charts1.png')
    plt.close()


# 2. Category Wise Sales Percentage
    plt.figure()
    colors=['#3A86FF','#8338EC','#FF006E','#FB5607','#FFBE0B']
    Category_sales = df.groupby('Category')['Sales_INR'].sum()
    Category_sales.plot(kind='pie', labels=Category_sales.index,colors=colors, autopct='%1.1f%%', textprops={'fontsize':8}, startangle=90, ax=plt.gca(), shadow=True)
    plt.title('Category Wise Sales %', color='blue', fontsize=17, fontweight='bold', fontfamily='serif')
    plt.ylabel("")
    plt.margins(y=0.15)
    plt.savefig('static/charts2.png')
    plt.close()

# 3. Category Wise Net Sales Percentage
    plt.figure()
    colors1=['#F7B7A3','#EA5F89','#9B3192','#57167E','#FFF1C9']
    Category_net_sales = df.groupby('Category')['Net_Sales_INR'].sum()
    Category_net_sales.plot(kind='pie', labels=Category_net_sales.index,colors=colors1, textprops={'fontsize':8},autopct='%1.1f%%', startangle=90, ax=plt.gca(), shadow=True)
    plt.title('Category Wise Net Sales %', color='blue', fontsize=17, fontweight='bold', fontfamily='serif')
    plt.ylabel("")
    plt.margins(y=0.15)
    plt.gca().set_facecolor('white')
    plt.savefig('static/charts3.png')
    plt.close()

# 4. Region Wise Net Sales
    plt.figure()
    ax = plt.gca()

    Region_Net_sales = df.groupby('Region')['Net_Sales_INR'].sum()
    Region_Net_sales.plot(kind='bar', width=0.6, ax=ax)

# Text Labels
    for i, value in enumerate(Region_Net_sales):
        ax.text(i, value, f'{value/1000:,.0f}K', ha='center', va='bottom', color='black', fontsize=8)

# Simple Rounded Bars
   
    for bar in list(ax.patches):
       x, y = bar.get_xy()
       w, h = bar.get_width(), bar.get_height()
       
       rounded = patches.FancyBboxPatch(
       (x, y), w, h,boxstyle="round,pad=0,rounding_size=0.15",facecolor="skyblue",edgecolor="none",
       mutation_aspect=h * 0.5  
    )
       bar.set_visible(False)
       ax.add_patch(rounded)

    plt.title('Region Wise Net sales', color='blue', fontsize=17, fontweight='bold', fontfamily='serif')
    plt.xlabel('Region', color='black', fontsize=13, fontweight='bold')
    plt.ylabel('Net Sales', color='black', fontsize=13, fontweight='bold')
    plt.xticks(rotation=40, fontsize=8, color='green', fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.yticks(fontsize=8, color='green', fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.ticklabel_format(style='plain', axis='y')
    plt.margins(y=0.15)
    ax.set_facecolor('white')

    plt.savefig('static/charts4.png')
    plt.close()

# 5. Segment Wise Sales and Net Sales (Group Bar)
    plt.figure()
    ax = plt.gca()
    Segment_sales_net_sales = df.groupby('Segment')[['Sales_INR', 'Net_Sales_INR']].sum()
    Segment_sales_net_sales.plot(kind='bar', color=['blue', 'skyblue'], edgecolor='yellow', width=0.7, ax=ax)
 
# Labels
    for container in ax.containers:
        labels = [f'{bar.get_height()/1000:.0f}K' for bar in container]
        ax.bar_label(container, labels=labels, padding=3, color='black', fontsize=10)

# Simple Rounded Bars
    for bar in list(ax.patches):
        x, y = bar.get_xy()
        w, h = bar.get_width(), bar.get_height()
        
    
        rounded = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.08",
        facecolor=bar.get_facecolor(),
        edgecolor='none',
        mutation_aspect=h * 0.5
    )
        bar.set_visible(False)
        ax.add_patch(rounded)

    plt.title('Segment Wise Sales and Net Sales (Group Bar)', color='blue', fontweight='bold', fontsize=17, fontfamily='serif')
    plt.ylabel('Amount', color='black', fontsize=13, fontweight='bold')
    plt.xlabel('Segment', color='black', fontsize=13, fontweight='bold')
    plt.legend(['Sales (INR)', 'Net Sales (INR)'])
    plt.xticks(color='green', rotation=20, fontsize=8, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.yticks(color='green', rotation=20, fontsize=8, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.ticklabel_format(style='plain', axis='y')
    #plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.margins(y=0.15)
    ax.set_facecolor('white')
    plt.savefig('static/charts5.png')
    plt.close()

# 6. Shipping Days Distribution
    plt.figure()
    sns.histplot(data=df, x='Shipping_Days', binwidth=0.90, kde=True, ax=plt.gca())
    plt.title('Shipping Days distribution', color='blue', fontweight='bold',fontsize=17, fontfamily='serif')
    plt.xlabel('Shipping_Days', color='black',fontsize=13,fontweight='bold')
    plt.ylabel('Count', color='black',fontsize=13,fontweight='bold')
    plt.xticks(color='green',fontsize=8,fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.yticks(color='green',fontsize=8, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.margins(y=0.15)
    plt.savefig('static/charts6.png')
    plt.close()


#charts 7- bar-net sales by segment and channel
    plt.figure()
    ax=plt.gca()
    seg_channel = df.groupby(['Segment', 'Channel'])['Net_Sales_INR'].sum().unstack()
    seg_channel.plot(kind='bar', width=0.75,color="blue",ax=ax)
    for container in ax.containers:
        label=[f'{bar.get_height()/1000:.0f}K' for bar in container]
        ax.bar_label(container,labels=label,padding=3,color='black',fontsize=10)
    
        for bar in container:
           x, y = bar.get_xy()
           w, h = bar.get_width(), bar.get_height()
           
           rounded = patches.FancyBboxPatch(
           (x, y), w, h,boxstyle="round,pad=0,rounding_size=0.15",facecolor="skyblue",edgecolor="none",
           mutation_aspect=h * 0.5  
           )
           bar.set_visible(False)
           ax.add_patch(rounded)                   
    plt.title('Net Sales by Segment and Channel', color='blue', fontsize=17, fontweight='bold', fontfamily='serif')
    plt.xlabel('Segment', color='black', fontstyle='italic', fontsize=12, fontweight='bold', fontfamily='serif')
    plt.ylabel('Net Sales (INR)', color='black', fontstyle='italic', fontsize=12, fontweight='bold', fontfamily='serif')
    plt.xticks(rotation=20, color='green', fontsize=8, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.yticks(rotation=20, color='green', fontsize=8, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.legend(title='Channel')
    plt.ticklabel_format(style='plain', axis='y')
    plt.margins(y=0.15)
    plt.savefig('static/charts7.png')
    plt.close()


# charts 8-Discount vs Profit Relationship
    plt.figure()
    sns.regplot(data=df,x='Discount',y='Profit_INR',ax=plt.gca())
    plt.title('Discount vs Profit Relationship',color='blue',fontweight='bold',fontsize=16, fontfamily='serif')
    plt.xlabel('Discount',color='black',fontsize=15,fontstyle='italic')
    plt.xticks(color='green',fontstyle='italic',fontsize=12, fontweight='bold', fontfamily='serif')
    plt.ylabel('Profit (INR)',color='black',fontsize=8,fontstyle='italic')
    plt.yticks(color='green',fontsize=8, fontstyle='italic', fontweight='bold', fontfamily='serif')
    #plt.grid(color='#047857',alpha=0.4)
    plt.margins(y=0.15)
    plt.savefig('static/charts8.png')
    plt.close()

#charts 9-Net Sales Outlier

    plt.figure()
    plt.boxplot(df[['Net_Sales_INR','Sales_INR','Profit_INR']])
    plt.title('Net Sales,Sales & Profit Outlier',color='blue',fontweight='bold',fontsize=17, fontfamily='serif')
    plt.ylabel('Net Sales (INR)',color='black',fontsize=15,fontstyle='italic')
    plt.yticks(rotation=40,color='green',fontsize=12, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.savefig('static/charts9.png')
    plt.close()

#chrats 10-line-monthly sales and trend
    plt.figure()
    month_order1=['January','February','March','April','May','June','July','August','September','October','November','December']
    df['month_clean']=df['month'].astype(str).str.strip()
    monthly_sales_trend=df.groupby('month_clean')['Sales_INR'].sum().reindex(month_order1)
    monthly_sales_trend.plot(kind='line',marker='o',color='black',linewidth=4,ax=plt.gca())
    for i, value in enumerate(monthly_sales_trend):
        plt.text(i, value, f'{value/1000000:,.0f}M', ha='center', va='bottom', color='black',rotation=30,fontweight='bold')
    plt.title('Monthly Sales Trend',color='blue',fontweight='bold',fontsize=17, fontfamily='serif')
    #plt.fill_between(range(len(monthly_sales_trend)),monthly_sales_trend.values,y2=0,color='yellow')
    plt.xlabel('Month',color='black',fontsize=15,fontstyle='italic')
    plt.ylabel('Sales (INR)',color='black',fontsize=15,fontstyle='italic')
    plt.xticks(range(len(month_order1)),month_order1,rotation=20,color='green',fontstyle='italic',fontweight='bold')
    plt.yticks(rotation=60,color='green',fontsize=8, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.ticklabel_format(style='plain',axis='y')
#plt.grid(color='blue',linestyle='--')
    plt.margins(y=0.20)
    plt.savefig('static/charts10.png')
    plt.close()


# charts 11-Day Sales Trend
    plt.figure()
    day_order=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    df['Day_clean']=df['day'].astype(str).str.strip()
    day_sales_trend=df.groupby('day')['Sales_INR'].sum().reindex(day_order)
    day_sales_trend.plot(kind='line',marker='o',color='black',linewidth=4,ax=plt.gca())
    for i, value in enumerate(day_sales_trend):
        plt.text(i, value, f'{value/1000000:,.0f}M', ha='center', va='bottom', color='black',rotation=30,fontweight='bold')
    plt.title('Day Sales Trend',color='blue',fontweight='bold',fontsize=17, fontfamily='serif')
    plt.fill_between(range(len(day_sales_trend)),day_sales_trend.values,y2=0,color='pink')
    plt.xlabel('Day',color='black',fontsize=15,fontstyle='italic')
    plt.ylabel('Sales (INR)',color='black',fontsize=15,fontstyle='italic')
    plt.xticks(range(len(day_sales_trend)),day_sales_trend.index,rotation=20,color='green',fontstyle='italic',fontweight='bold')
    plt.yticks(rotation=60,color='green',fontsize=8, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.ticklabel_format(style='plain',axis='y')
#plt.grid(color='green',linestyle='--')
#plt.gca().set_facecolor('pink')
    plt.margins(y=0.20)
    plt.savefig('static/charts11.png')
    plt.close()

#charts 12-Category Wise Net Sales

    plt.figure()
    ax = plt.gca()

    Category_Net_sales = df.groupby('Category')['Net_Sales_INR'].sum()
    Category_Net_sales.plot(kind='barh', color='skyblue', width=0.6, ax=ax)

# Text Labels
    for i, value in enumerate(Category_Net_sales):
        ax.text(value, i, f' {value/1000000:,.0f}M', va='center', ha='left', color='black')

# Rounded Bars
    for bar in ax.containers[0]:
        x = bar.get_x()
        y = bar.get_y()
        w, h = bar.get_width(), bar.get_height()
    
        bar.set_visible(False)
    
        rounded = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.20",
        facecolor="skyblue",
        edgecolor="none"
        )
        ax.add_patch(rounded)

    plt.title('Category Wise Net Sales', color='blue', fontweight='bold', fontsize=17, fontfamily='serif')
    plt.xlabel('Net Sales', color='black', fontsize=17, fontstyle='italic')
    plt.ylabel('Category', color='black', fontsize=17, fontstyle='italic')
    plt.xticks(rotation=20, color='green', fontstyle='italic', fontweight='bold', fontsize=8)
    plt.yticks(rotation=60, color='green', fontstyle='italic', fontweight='bold', fontsize=8)
    plt.xlim(0, Category_Net_sales.max() * 1.15)
    plt.savefig('static/charts12.png')
    plt.close()


#charts 13-Monthly Sales vs Profit Group Bar

    plt.figure()
    month_order1=['January','February','March','April','May','June','July','August','September','October','November','December']
    monthly_sale_profit=df.groupby('month')[['Net_Sales_INR','Profit_INR']].sum().reindex(month_order1)
    monthly_sale_profit.plot(kind='bar',color=['skyblue','grey'],width=0.75,ax=plt.gca())

    for container in plt.gca().containers:
        labels = [f'{bar.get_height()/1000000:.0f}M' for bar in container]
        plt.bar_label(container, labels=labels, padding=3, color='black',fontsize=12)

    plt.title('Monthly Sales vs Profit Group Bar',color='blue',fontsize=17,fontweight='bold', fontfamily='serif')
    plt.xlabel('Month',color='black',fontsize=8,fontstyle='italic',fontweight='bold')
    plt.ylabel('Amount (INR)',color='black',fontsize=17,fontstyle='italic',fontweight='bold')
    plt.xticks(range(len(month_order1)),month_order1,rotation=20,color='green',fontstyle='italic',fontweight='bold',fontsize=12)
    plt.yticks(rotation=60,color='green',fontstyle='italic',fontweight='bold',fontsize=8)
    plt.ticklabel_format(style='plain',axis='y')
    plt.legend(['Sales (INR)','Profit (INR)'])
    #plt.grid(axis='y',linestyle='--',alpha=0.6)
    plt.margins(y=0.15)
    plt.savefig('static/charts13.png')
    plt.close()

#charts 14-Sales Correlation Heatmap
    plt.figure()
    columns=['Sales_INR','Profit_INR','Quantity','Discount','Unit_Price_INR']
    corr=df[columns].corr()
    sns.heatmap(corr,annot=True,cmap='coolwarm',fmt='.2f',ax=plt.gca())
    plt.title('Sales Correlation Heatmap',color='black',fontsize=17,fontweight='bold', fontfamily='serif')
    plt.savefig('static/charts14.png')
    plt.close()

#charts 15-City Wise Net sales
    plt.figure()
    City_Net_sales=df.groupby('City')['Net_Sales_INR'].sum()
    City_Net_sales.plot(kind='bar',color='#a78bfa',edgecolor='white',width=0.9,linewidth=2,alpha=0.5,ax=plt.gca())
    for i,value in enumerate(City_Net_sales):
        plt.text(i,value,f'{value/1000000:,.0f}M',ha='center',va='bottom',color='black')
    plt.title('City Wise Net sales',color='blue',fontsize=17,fontweight='bold', fontfamily='serif')
    plt.xlabel('City',color='black',fontsize=12,fontweight='bold', fontfamily='serif')
    plt.ylabel('Net Sales',color='black',fontsize=15,fontweight='bold', fontfamily='serif')
    plt.xticks(rotation=30,fontsize=8,color='green',fontstyle='italic',fontweight='bold',fontfamily='serif')
    plt.yticks(rotation=60,fontsize=8,color='green',fontstyle='italic',fontweight='bold',fontfamily='serif')
    plt.ticklabel_format(style='plain',axis='y')
    plt.margins(y=0.20)
    plt.savefig('static/charts15.png')

#  Dashboard Background Color

    plt.gcf().set_facecolor("#72c739")
    plt.tight_layout()
    plt.close()
   
@app.route("/")
def home():

    bar_charts()
    return render_template('index.html')
if __name__=='__main__':
    app.run(debug=True)

