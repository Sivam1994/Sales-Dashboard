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
    plt.figure()
    payment_colors = ['#4E79A7', '#F28E2B', '#E15759', '#76B7B2', '#59A14F']
    payment = df['Payment_Method'].value_counts()
    plt.pie(payment, labels=payment.index,colors=payment_colors, textprops={'fontsize':10},wedgeprops={'width': 0.3}, autopct='%1.1f%%', pctdistance=0.80,radius=0.7, startangle=90, shadow=True)
    plt.title('Payment Method',fontweight='bold',fontsize=17,color='blue', fontfamily='serif')
    plt.axis('equal')
    plt.margins(y=0.15)
    plt.savefig('static/charts1.png')
    plt.close()


# 2. Category Wise Sales Percentage
    plt.figure()
    colors=['#3A86FF','#8338EC','#FF006E','#FB5607','#FFBE0B']
    Category_sales = df.groupby('Category')['Sales_INR'].sum()
    Category_sales.plot(kind='pie', labels=Category_sales.index,colors=colors, autopct='%1.1f%%', textprops={'fontsize':10}, startangle=90, ax=plt.gca(), shadow=True)
    plt.title('Category Wise Sales %', color='blue', fontsize=17, fontweight='bold', fontfamily='serif')
    plt.ylabel("")
    plt.margins(y=0.15)
    plt.savefig('static/charts2.png')
    plt.close()

# 3. Category Wise Net Sales Percentage
    plt.figure()
    colors1=['#F7B7A3','#EA5F89','#9B3192','#57167E','#FFF1C9']
    Category_net_sales = df.groupby('Category')['Net_Sales_INR'].sum()
    Category_net_sales.plot(kind='pie', labels=Category_net_sales.index,colors=colors1, textprops={'fontsize':10},autopct='%1.1f%%', startangle=90, ax=plt.gca(), shadow=True)
    plt.title('Category Wise Net Sales %', color='blue', fontsize=17, fontweight='bold', fontfamily='serif')
    plt.ylabel("")
    plt.margins(y=0.15)
    plt.gca().set_facecolor('white')
    plt.savefig('static/charts3.png')
    plt.close()

# 4. Region Wise Net Sales
    plt.figure()
    Region_Net_sales = df.groupby('Region')['Net_Sales_INR'].sum()
    Region_Net_sales.plot(kind='bar', color='skyblue', edgecolor='black', width=0.9, linewidth=2,alpha=0.5, ax=plt.gca())
    for i, value in enumerate(Region_Net_sales):
        plt.text(i, value, f'{value/1000:,.0f}K', ha='center', va='bottom', color='blue',fontsize=10)


    for bar in plt.gca().patches:
        x=bar.get_x()
        y=bar.get_y()
        w=bar.get_width()
        h=bar.get_height()

    rounded =patches.FancyBboxPatch(
        (x,y),
        w,
        h,
        boxstyle="round,pad=0,rounding_size=0.55",
        facecolor="#DCE4EE",
        edgecolor="#6E85A0"
)
    plt.gca().add_patch(rounded)

    plt.title('Region Wise Net sales', color='blue', fontsize=17, fontweight='bold', fontfamily='serif')
    plt.xlabel('Region', color='black', fontsize=13, fontweight='bold')
    plt.ylabel('Net Sales', color='black', fontsize=13, fontweight='bold')
    plt.xticks(rotation=40, fontsize=12, color='green', fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.yticks(fontsize=12, color='green', fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.ticklabel_format(style='plain', axis='y')
    plt.margins(y=0.15)
    plt.gca().set_facecolor('white')
    plt.savefig('static/charts4.png')
    plt.close()

# 5. Segment Wise Sales and Net Sales (Group Bar)
    plt.figure()
    Segment_sales_net_sales = df.groupby('Segment')[['Sales_INR', 'Net_Sales_INR']].sum()
    Segment_sales_net_sales.plot(kind='bar', color=['blue', 'skyblue'], edgecolor='yellow', ax=plt.gca())
    plt.title('Segment Wise Sales and Net Sales (Group Bar)', color='blue', fontweight='bold',fontsize=17, fontfamily='serif')
    for container in plt.gca().containers:
        labels = [f'{bar.get_height()/1000:.0f}K' for bar in container]
        plt.bar_label(container, labels=labels, padding=3, color='blue',fontsize=12)
    plt.ylabel('Amount', color='black',fontsize=13,fontweight='bold')
    plt.xlabel('Segment', color='black',fontsize=13,fontweight='bold')
    plt.legend(['Sales (INR)', 'Net Sales (INR)'])
    plt.xticks(color='green', rotation=40,fontsize=10, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.yticks(color='green', rotation=40,fontsize=10, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.ticklabel_format(style='plain', axis='y')
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.margins(y=0.15)
    plt.gca().set_facecolor('white')
    plt.savefig('static/charts5.png')
    plt.close()

# 6. Shipping Days Distribution
    plt.figure()
    sns.histplot(data=df, x='Shipping_Days', binwidth=0.90, kde=True, ax=plt.gca())
    plt.title('Shipping Days distribution', color='blue', fontweight='bold',fontsize=17, fontfamily='serif')
    plt.xlabel('Shipping_Days', color='black',fontsize=13,fontweight='bold')
    plt.ylabel('Count', color='black',fontsize=13,fontweight='bold')
    plt.xticks(color='green',fontsize=12,fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.yticks(color='green',fontsize=12, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.margins(y=0.15)
    plt.savefig('static/charts6.png')
    plt.close()


#7
    plt.figure()
#charts 1- bar-net sales by segment and channel
    seg_channel=df.groupby(['Segment','Channel'])['Net_Sales_INR'].sum().unstack()
    seg_channel.plot(kind='bar',ax=plt.gca())
    plt.title('Net Sales by Segment and Channel',color='blue',fontsize=17,fontweight='bold', fontfamily='serif')
    plt.xlabel('Segment',color='black',fontstyle='italic',fontsize=12, fontweight='bold', fontfamily='serif')
    plt.ylabel('Net Sales (INR)',color='black',fontstyle='italic',fontsize=12, fontweight='bold', fontfamily='serif')
    plt.xticks(rotation=40,color='green',fontsize=12, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.yticks(rotation=40,color='green',fontsize=12, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.legend(title='Channel')
    plt.ticklabel_format(style='plain',axis='y')
    plt.margins(y=0.15)
    plt.savefig('static/charts7.png')
    plt.close()

    plt.figure()
    sns.regplot(data=df,x='Discount',y='Profit_INR',ax=plt.gca())
    plt.title('Discount vs Profit Relationship',color='blue',fontweight='bold',fontsize=16, fontfamily='serif')
    plt.xlabel('Discount',color='black',fontsize=15,fontstyle='italic')
    plt.xticks(color='green',fontstyle='italic',fontsize=12, fontweight='bold', fontfamily='serif')
    plt.ylabel('Profit (INR)',color='black',fontsize=15,fontstyle='italic')
    plt.yticks(color='green',fontsize=12, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.grid(color='#047857',alpha=0.4)
    plt.margins(y=0.15)
    plt.savefig('static/charts8.png')
    plt.close()


    plt.figure()
    plt.boxplot(df['Net_Sales_INR'])
    plt.title('Net Sales Outlier',color='blue',fontweight='bold',fontsize=17, fontfamily='serif')
    plt.ylabel('Net Sales (INR)',color='black',fontsize=15,fontstyle='italic')
    plt.yticks(rotation=40,color='green',fontsize=12, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.savefig('static/charts9.png')
    plt.close()

#chrats 4-line-monthly sales and trend
    plt.figure()
    month_order1=['January','February','March','April','May','June','July','August','September','October','November','December']
    df['month_clean']=df['month'].astype(str).str.strip()
    monthly_sales_trend=df.groupby('month_clean')['Sales_INR'].sum().reindex(month_order1)
    monthly_sales_trend.plot(kind='line',marker='o',linestyle='--',color='black',linewidth=2,ax=plt.gca())
    for i, value in enumerate(monthly_sales_trend):
        plt.text(i, value, f'{value/1000000:,.0f}M', ha='center', va='bottom', color='blue',rotation=30,fontweight='bold')
    plt.title('Monthly Sales Trend',color='blue',fontweight='bold',fontsize=17, fontfamily='serif')
    plt.fill_between(range(len(monthly_sales_trend)),monthly_sales_trend.values,y2=0,color='yellow')
    plt.xlabel('Month',color='black',fontsize=15,fontstyle='italic')
    plt.ylabel('Sales (INR)',color='black',fontsize=15,fontstyle='italic')
    plt.xticks(range(len(month_order1)),month_order1,rotation=30,color='green',fontstyle='italic',fontweight='bold')
    plt.yticks(rotation=40,color='green',fontsize=12, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.ticklabel_format(style='plain',axis='y')
#plt.grid(color='blue',linestyle='--')
    plt.margins(y=0.20)
    plt.savefig('static/charts10.png')
    plt.close()



    plt.figure()
    day_order=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    df['Day_clean']=df['day'].astype(str).str.strip()
    day_sales_trend=df.groupby('day')['Sales_INR'].sum().reindex(day_order)
    day_sales_trend.plot(kind='line',marker='o',linestyle='--',color='black',linewidth=2,ax=plt.gca())
    for i, value in enumerate(day_sales_trend):
        plt.text(i, value, f'{value/1000000:,.0f}M', ha='center', va='bottom', color='blue',rotation=30,fontweight='bold')
    plt.title('Day Sales Trend',color='blue',fontweight='bold',fontsize=17, fontfamily='serif')
    plt.fill_between(range(len(day_sales_trend)),day_sales_trend.values,y2=0,color='pink')
    plt.xlabel('Day',color='black',fontsize=15,fontstyle='italic')
    plt.ylabel('Sales (INR)',color='black',fontsize=15,fontstyle='italic')
    plt.xticks(range(len(day_sales_trend)),day_sales_trend.index,rotation=30,color='green',fontstyle='italic',fontweight='bold')
    plt.yticks(rotation=40,color='green',fontsize=12, fontstyle='italic', fontweight='bold', fontfamily='serif')
    plt.ticklabel_format(style='plain',axis='y')
#plt.grid(color='green',linestyle='--')
#plt.gca().set_facecolor('pink')
    plt.margins(y=0.20)
    plt.savefig('static/charts11.png')
    plt.close()


    plt.figure()
    Category_Net_sales=df.groupby('Category')['Net_Sales_INR'].sum()
    colors=['skyblue']
    Category_Net_sales.plot(kind='barh', color=colors,edgecolor='yellow',linewidth=1,alpha=0.5,width=0.8,ax=plt.gca())
    for i, value in enumerate(Category_Net_sales):
        plt.text(value, i, f' {value/1000000:,.0f}M', va='center', ha='left',color='blue')
    plt.title('Category Wise Net Sales',color='blue',fontweight='bold',fontsize=17, fontfamily='serif')
    plt.xlabel('Net Sales',color='black',fontsize=17,fontstyle='italic')
    plt.ylabel('Category', color='black',fontsize=17,fontstyle='italic')
    plt.xticks(rotation=30,color='green',fontstyle='italic',fontweight='bold',fontsize=12)
    plt.yticks(rotation=30,color='green',fontstyle='italic',fontweight='bold',fontsize=12)
    plt.xlim(0, Category_Net_sales.max() * 1.15)
    plt.savefig('static/charts12.png')
    plt.close()


    plt.figure()
    month_order1=['January','February','March','April','May','June','July','August','September','October','November','December']
    monthly_sale_profit=df.groupby('month')[['Net_Sales_INR','Profit_INR']].sum().reindex(month_order1)
    monthly_sale_profit.plot(kind='bar',color=['skyblue','grey'],width=0.75,ax=plt.gca())

    for container in plt.gca().containers:
        labels = [f'{bar.get_height()/1000000:.0f}M' for bar in container]
        plt.bar_label(container, labels=labels, padding=3, color='blue',fontsize=12)

    plt.title('Monthly Sales vs Profit Group Bar',color='blue',fontsize=17,fontweight='bold', fontfamily='serif')
    plt.xlabel('Month',color='black',fontsize=15,fontstyle='italic',fontweight='bold')
    plt.ylabel('Amount (INR)',color='black',fontsize=17,fontstyle='italic',fontweight='bold')
    plt.xticks(range(len(month_order1)),month_order1,rotation=30,color='green',fontstyle='italic',fontweight='bold',fontsize=12)
    plt.yticks(rotation=30,color='green',fontstyle='italic',fontweight='bold',fontsize=12)
    plt.ticklabel_format(style='plain',axis='y')
    plt.legend(['Sales (INR)','Profit (INR)'])
    plt.grid(axis='y',linestyle='--',alpha=0.6)
    plt.margins(y=0.15)
    plt.savefig('static/charts13.png')
    plt.close()


    plt.figure()
    columns=['Sales_INR','Profit_INR','Quantity','Discount','Unit_Price_INR']
    corr=df[columns].corr()
    sns.heatmap(corr,annot=True,cmap='coolwarm',fmt='.2f',ax=plt.gca())
    plt.title('Sales Correlation Heatmap',color='blue',fontsize=17,fontweight='bold', fontfamily='serif')
    plt.savefig('static/charts14.png')
    plt.close()


    plt.figure()
    City_Net_sales=df.groupby('City')['Net_Sales_INR'].sum()
    City_Net_sales.plot(kind='bar',color='#a78bfa',edgecolor='white',width=0.9,linewidth=2,alpha=0.5,ax=plt.gca())
    for i,value in enumerate(City_Net_sales):
        plt.text(i,value,f'{value/1000000:,.0f}M',ha='center',va='bottom',color='blue')
    plt.title('City Wise Net sales',color='blue',fontsize=17,fontweight='bold', fontfamily='serif')
    plt.xlabel('City',color='black',fontsize=12,fontweight='bold', fontfamily='serif')
    plt.ylabel('Net Sales',color='black',fontsize=15,fontweight='bold', fontfamily='serif')
    plt.xticks(rotation=60,fontsize=10,color='green',fontstyle='italic',fontweight='bold',fontfamily='serif')
    plt.yticks(rotation=40,fontsize=12,color='green',fontstyle='italic',fontweight='bold',fontfamily='serif')
    plt.ticklabel_format(style='plain',axis='y')
    plt.margins(y=0.20)
    plt.savefig('static/charts15.png')

# Motha Dashboard Background Color

    plt.gcf().set_facecolor("#72c739")
    plt.tight_layout()
    plt.close()
   
@app.route("/")
def home():
    bar_charts()
    return render_template('index.html')
if __name__=='__main__':
    app.run(debug=True)

