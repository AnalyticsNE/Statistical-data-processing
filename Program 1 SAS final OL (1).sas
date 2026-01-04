/*Q1 SUMMARY STATISTICS: includes mean, std dev, median, N and number of n miss*/
proc means data=sashelp.iris n nmiss mean stddev median;
  var PetalLength PetalWidth;
run;

/*creates a histogram for PetalLength*/
proc univariate data=sashelp.iris plots;
  var PetalLength;
  histogram PetalLength;
  inset n nmiss mean stddev median / position=ne;
run;

/*Q2 Normality check :generates test for normality, creates a qq plot and capture skewness*/
proc univariate data=sashelp.iris normal;
  var PetalLength;
  qqplot PetalLength;
  ods output Moments=SkewnessOut;
run;

/*Q3 Frequency table*/
proc freq data=sashelp.iris;
  table Species;
run;

/*Q4 Box plot for PetalLength (species), removing Virginica*/
data iris_filtered;
  set sashelp.iris;
  if Species ne 'Virginica';
run;

proc sgplot data=iris_filtered;
  vbox PetalLength / category=Species;
run;

/* PART 2 One- sample tests
Q1 t-test for mean with normality test histogram and box plot*/
proc ttest data=sashelp.heart h0=150 plots=all;
  var Weight;
run;

proc univariate data=sashelp.heart normal;
  var Weight;
run;

/* PART 3 Two-sample tests
Q1 separate histograms and box-plots for systolic blood pressure*/
proc sgplot data=sashelp.heart;
  histogram Systolic / group=Sex;
run;
  
proc sgplot data=sashelp.heart;
  vbox Systolic / category=Sex;
run; 

/*Q2 Normality tests by sex*/
proc univariate data=sashelp.heart normal;
  class sex;
  var systolic;
  histogram systolic / normal;
  qqplot systolic / normal(mu=est sigma=est);
run;  

/*Q3 t-test (1% significance level) for systolic, comparing males and females*/
proc ttest data=sashelp.heart alpha=0.01;
  class Sex;
  var Systolic;
run;

/*PART 4 Linear regression analysis
Q1 Multiple linear regression and multicollinearity check*/
proc reg data=sashelp.cars;
  model MSRP = Horsepower Weight Length / vif collin;
run;
quit;  
