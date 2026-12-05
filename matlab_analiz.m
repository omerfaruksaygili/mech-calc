% mech-calc: Python'dan uretilen tork_verisi.csv dosyasinin MATLAB analizi
veri = readtable("tork_verisi.csv");

devir = veri.Devir_rpm;
tork  = veri.Tork_Nm;

fprintf("Maksimum Tork: %.2f N.m\n", max(tork));
fprintf("Minimum Tork : %.2f N.m\n", min(tork));
fprintf("Ortalama Tork: %.2f N.m\n", mean(tork));

figure;
plot(devir, tork, "LineWidth", 2);
grid on;
xlabel("Devir (rpm)");
ylabel("Tork (N.m)");
title("MATLAB Analizi: Tork - Devir Egrisi");