data=load('try.csv');
t=data(:,5);
y=data(:,4);
figure; 
plot(t, y, 'b-', 'LineWidth', 1.5); 
grid on; 
xlabel('时间'); 
ylabel('收盘价'); 
title('收盘价拟合'); 


axis([min(t) max(t) min(y) max(y)]);
hold on;
y=data(:,3);
plot(t,y,'r-', 'LineWidth', 0.8);
legend('拟合','真值ֵ')