import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from pathlib import Path

min_voltage = 48
sec_in_hour = 3600.0
sigma_no = 10
dt_time_zone = pd.Timedelta(hours=1)
scale_y = 1e-9
dir_caen_path = Path("/media/michal/Dane/pomiary/stabilnosc_max_E/20261123_stabilnosc/run_test_09_11_2026_Co-60_47i15i45i17_CFD_16ns")

df_caen_ch0 = pd.read_csv(dir_caen_path / 'dataCH0.csv', sep='\t')

file_afe_path = Path('/media/michal/Dane/pomiary/log_20261109_102354.csv')
df_afe = pd.read_csv(file_afe_path, sep=',', header=[0,1,2])


fig_ch0, ax1_ch0 = plt.subplots(3,1)

afe_ch0_timestamp_T = pd.to_datetime(df_afe["47", "timestamp T", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch0_T = df_afe["47", "T", "slave"]

afe_ch0_timestamp_U = pd.to_datetime(df_afe["47", "timestamp U", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch0_U = df_afe["47", "U", "slave"]

afe_ch0_timestamp_I = pd.to_datetime(df_afe["47", "timestamp I", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch0_I = df_afe["47", "I", "slave"]

x_ch0 = pd.to_datetime(df_caen_ch0.get("timestamp"), unit='s')
dt_afe_caen_ch0_timestamp_T = x_ch0[0] - afe_ch0_timestamp_T[0]
dt_afe_caen_ch0_timestamp_T = dt_afe_caen_ch0_timestamp_T.total_seconds()
dt_ch0_max_E = ((x_ch0 - x_ch0[0]).dt.total_seconds() + dt_afe_caen_ch0_timestamp_T)/sec_in_hour

dt_ch0_T = afe_ch0_timestamp_T - afe_ch0_timestamp_T[0]
dt_ch0_T = dt_ch0_T.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch0_U = afe_ch0_timestamp_U - afe_ch0_timestamp_U[0]
dt_ch0_U = dt_ch0_U.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch0_I = afe_ch0_timestamp_I - afe_ch0_timestamp_I[0]
dt_ch0_I = dt_ch0_I.astype("timedelta64[s]")/np.timedelta64(1, "h")

y_ch0 = df_caen_ch0.get("max")

ax1_ch0[0].set_title('Ch0/Slave 47', fontsize=18)


# print("x0_caen",x0_caen)

x0_caen=x_ch0[0].strftime('%Y-%m-%d %H:%M')
ax1_ch0[0].text(0,1,x0_caen, fontsize=18, color='blue', transform=ax1_ch0[0].transAxes)

x0_afe=afe_ch0_timestamp_T[0].strftime('%Y-%m-%d %H:%M:%S')
ax1_ch0[0].text(0.7,1,x0_afe, fontsize=18, color='red', transform=ax1_ch0[0].transAxes)

ax1_ch0[0].set_xlabel('time [h]', fontsize=18)
ax1_ch0[0].set_ylabel('max E', fontsize=18, color='blue')


ax1_ch0[0].plot(dt_ch0_max_E, y_ch0, color ='blue')

ax1_ch0[1].set_xlabel('time [h]', fontsize=18)
ax1_ch0[1].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch0[1].plot(dt_ch0_max_E, y_ch0, color ='blue')

ax1_ch0[2].set_xlabel('time [h]', fontsize=18)
ax1_ch0[2].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch0[2].plot(dt_ch0_max_E, y_ch0, color ='blue')

ax1_ch0[0].tick_params(axis="both", which="major", labelsize=17)
ax1_ch0[0].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch0[1].tick_params(axis="both", which="major", labelsize=17)
ax1_ch0[1].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch0[2].tick_params(axis="both", which="major", labelsize=17)
ax1_ch0[2].tick_params(axis="both", which="minor", labelsize=14)

condition_U = (afe_ch0_U > min_voltage)
print("incorect data Ch0/Slave 47 U", afe_ch0_U[~condition_U])
afe_ch0_U = afe_ch0_U[condition_U]
dt_ch0_U = dt_ch0_U[condition_U]

mean_I = afe_ch0_I.mean()
stdev_I = afe_ch0_I.std()
condition_I = np.abs(afe_ch0_I - mean_I) < sigma_no * stdev_I
afe_ch0_I = afe_ch0_I[condition_I]
dt_ch0_I = dt_ch0_I[condition_I]

ax2_ch0 = list()
ax2_ch0.append(ax1_ch0[0].twinx())
ax2_ch0.append(ax1_ch0[1].twinx())
ax2_ch0.append(ax1_ch0[2].twinx())

ax2_ch0[0].plot(dt_ch0_T, afe_ch0_T, color ='red')
ax2_ch0[0].set_ylabel('T [C]', fontsize=18, color='red')
ax2_ch0[0].tick_params(axis="both", which="major", labelsize=17)
ax2_ch0[0].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch0[1].plot(dt_ch0_U, afe_ch0_U, color ='red')
ax2_ch0[1].set_ylabel('U [V]', fontsize=18, color='red')
ax2_ch0[1].tick_params(axis="both", which="major", labelsize=17)
ax2_ch0[1].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch0[2].plot(dt_ch0_I, afe_ch0_I, color ='red')
ax2_ch0[2].set_ylabel('I [nA]', fontsize=18, color='red')
ax2_ch0[2].tick_params(axis="both", which="major", labelsize=17)
ax2_ch0[2].tick_params(axis="both", which="minor", labelsize=14)


ticks_y = ticker.FuncFormatter(lambda x, pos: '{0:g}'.format(x/scale_y))
ax2_ch0[2].yaxis.set_major_formatter(ticks_y)

plt.show()
plt.close(fig_ch0)


df_caen_ch1 = pd.read_csv(dir_caen_path / 'dataCH1.csv', sep='\t')

fig_ch1, ax1_ch1 = plt.subplots(3,1)

afe_ch1_timestamp_T = pd.to_datetime(df_afe["47", "timestamp T", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch1_T = df_afe["47", "T", "master"]

afe_ch1_timestamp_U = pd.to_datetime(df_afe["47", "timestamp U", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch1_U = df_afe["47", "U", "master"]

afe_ch1_timestamp_I = pd.to_datetime(df_afe["47", "timestamp I", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch1_I = df_afe["47", "I", "master"]

x_ch1 = pd.to_datetime(df_caen_ch1.get("timestamp"), unit='s')
dt_afe_caen_ch1_timestamp_T = x_ch1[0] - afe_ch1_timestamp_T[0]
dt_afe_caen_ch1_timestamp_T = dt_afe_caen_ch1_timestamp_T.total_seconds()
dt_ch1_max_E = ((x_ch1 - x_ch1[0]).dt.total_seconds() + dt_afe_caen_ch1_timestamp_T)/sec_in_hour

dt_ch1_T = afe_ch1_timestamp_T - afe_ch1_timestamp_T[0]
dt_ch1_T = dt_ch1_T.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch1_U = afe_ch1_timestamp_U - afe_ch1_timestamp_U[0]
dt_ch1_U = dt_ch1_U.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch1_I = afe_ch1_timestamp_I - afe_ch1_timestamp_I[0]
dt_ch1_I = dt_ch1_I.astype("timedelta64[s]")/np.timedelta64(1, "h")

y_ch1 = df_caen_ch1.get("max")

ax1_ch1[0].set_title('Ch1/Master 47', fontsize=18)

x1_caen=x_ch1[0].strftime('%Y-%m-%d %H:%M')
ax1_ch1[0].text(0,1,x1_caen, fontsize=18, color='blue', transform=ax1_ch1[0].transAxes)

x1_afe=afe_ch1_timestamp_T[0].strftime('%Y-%m-%d %H:%M:%S')
ax1_ch1[0].text(0.7,1,x1_afe, fontsize=18, color='red', transform=ax1_ch1[0].transAxes)

ax1_ch1[0].set_xlabel('time [h]', fontsize=18)
ax1_ch1[0].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch1[0].plot(dt_ch1_max_E, y_ch1, color ='blue')

ax1_ch1[1].set_xlabel('time [h]', fontsize=18)
ax1_ch1[1].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch1[1].plot(dt_ch1_max_E, y_ch1, color ='blue')

ax1_ch1[2].set_xlabel('time [h]', fontsize=18)
ax1_ch1[2].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch1[2].plot(dt_ch1_max_E, y_ch1, color ='blue')

ax1_ch1[0].tick_params(axis="both", which="major", labelsize=17)
ax1_ch1[0].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch1[1].tick_params(axis="both", which="major", labelsize=17)
ax1_ch1[1].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch1[2].tick_params(axis="both", which="major", labelsize=17)
ax1_ch1[2].tick_params(axis="both", which="minor", labelsize=14)

condition_U = (afe_ch1_U > min_voltage)
print("incorect data Ch1/Master 47 U", afe_ch1_U[~condition_U])
afe_ch1_U = afe_ch1_U[condition_U]
dt_ch1_U = dt_ch1_U[condition_U]

mean_I = afe_ch1_I.mean()
stdev_I = afe_ch1_I.std()
condition_I = np.abs(afe_ch1_I - mean_I) < sigma_no * stdev_I
afe_ch1_I = afe_ch1_I[condition_I]
dt_ch1_I = dt_ch1_I[condition_I]

ax2_ch1 = list()
ax2_ch1.append(ax1_ch1[0].twinx())
ax2_ch1.append(ax1_ch1[1].twinx())
ax2_ch1.append(ax1_ch1[2].twinx())

ax2_ch1[0].plot(dt_ch1_T, afe_ch1_T, color ='red')
ax2_ch1[0].set_ylabel('T [C]', fontsize=18, color='red')
ax2_ch1[0].tick_params(axis="both", which="major", labelsize=17)
ax2_ch1[0].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch1[1].plot(dt_ch1_U, afe_ch1_U, color ='red')
ax2_ch1[1].set_ylabel('U [V]', fontsize=18, color='red')
ax2_ch1[1].tick_params(axis="both", which="major", labelsize=17)
ax2_ch1[1].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch1[2].plot(dt_ch1_I, afe_ch1_I, color ='red')
ax2_ch1[2].set_ylabel('I [nA]', fontsize=18, color='red')
ax2_ch1[2].tick_params(axis="both", which="major", labelsize=17)
ax2_ch1[2].tick_params(axis="both", which="minor", labelsize=14)

ticks_y = ticker.FuncFormatter(lambda x, pos: '{0:g}'.format(x/scale_y))
ax2_ch1[2].yaxis.set_major_formatter(ticks_y)

plt.show()
plt.close(fig_ch1)

df_caen_ch2 = pd.read_csv(dir_caen_path / 'dataCH2.csv', sep='\t')

fig_ch2, ax1_ch2 = plt.subplots(3,1)

afe_ch2_timestamp_T = pd.to_datetime(df_afe["15", "timestamp T", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch2_T = df_afe["15", "T", "slave"]

afe_ch2_timestamp_U = pd.to_datetime(df_afe["15", "timestamp U", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch2_U = df_afe["15", "U", "slave"]

afe_ch2_timestamp_I = pd.to_datetime(df_afe["15", "timestamp I", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch2_I = df_afe["15", "I", "slave"]

x_ch2 = pd.to_datetime(df_caen_ch2.get("timestamp"), unit='s')
dt_afe_caen_ch2_timestamp_T = x_ch2[0] - afe_ch2_timestamp_T[0]
dt_afe_caen_ch2_timestamp_T = dt_afe_caen_ch2_timestamp_T.total_seconds()
dt_ch2_max_E = ((x_ch2 - x_ch2[0]).dt.total_seconds() + dt_afe_caen_ch2_timestamp_T)/sec_in_hour

dt_ch2_T = afe_ch2_timestamp_T - afe_ch2_timestamp_T[0]
dt_ch2_T = dt_ch2_T.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch2_U = afe_ch2_timestamp_U - afe_ch2_timestamp_U[0]
dt_ch2_U = dt_ch2_U.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch2_I = afe_ch2_timestamp_I - afe_ch2_timestamp_I[0]
dt_ch2_I = dt_ch2_I.astype("timedelta64[s]")/np.timedelta64(1, "h")

y_ch2 = df_caen_ch2.get("max")

ax1_ch2[0].set_title('Ch2/Slave 15', fontsize=18)

x0_caen = x_ch2[0].strftime('%Y-%m-%d %H:%M')
ax1_ch2[0].text(0,1,x0_caen, fontsize=18, color='blue', transform=ax1_ch2[0].transAxes)

x2_afe = afe_ch2_timestamp_T[0].strftime('%Y-%m-%d %H:%M:%S')
ax1_ch2[0].text(0.7,1,x0_afe, fontsize=18, color='red', transform=ax1_ch2[0].transAxes)

ax1_ch2[0].set_xlabel('time [h]', fontsize=18)
ax1_ch2[0].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch2[0].plot(dt_ch2_max_E, y_ch2, color ='blue')

ax1_ch2[1].set_xlabel('time [h]', fontsize=18)
ax1_ch2[1].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch2[1].plot(dt_ch2_max_E, y_ch2, color ='blue')

ax1_ch2[2].set_xlabel('time [h]', fontsize=18)
ax1_ch2[2].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch2[2].plot(dt_ch2_max_E, y_ch2, color ='blue')

ax1_ch2[0].tick_params(axis="both", which="major", labelsize=17)
ax1_ch2[0].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch2[1].tick_params(axis="both", which="major", labelsize=17)
ax1_ch2[1].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch2[2].tick_params(axis="both", which="major", labelsize=17)
ax1_ch2[2].tick_params(axis="both", which="minor", labelsize=14)

condition_U = (afe_ch2_U > min_voltage)
print("incorect data Ch2/Slave 15 U", afe_ch2_U[~condition_U])
afe_ch2_U = afe_ch2_U[condition_U]
dt_ch2_U = dt_ch2_U[condition_U]

mean_I = afe_ch2_I.mean()
stdev_I = afe_ch2_I.std()
condition_I = np.abs(afe_ch2_I - mean_I) < sigma_no * stdev_I
afe_ch2_I = afe_ch2_I[condition_I]
dt_ch2_I = dt_ch2_I[condition_I]

ax2_ch2 = list()
ax2_ch2.append(ax1_ch2[0].twinx())
ax2_ch2.append(ax1_ch2[1].twinx())
ax2_ch2.append(ax1_ch2[2].twinx())

ax2_ch2[0].plot(dt_ch2_T, afe_ch2_T, color ='red')
ax2_ch2[0].set_ylabel('T [C]', fontsize=18, color='red')
ax2_ch2[0].tick_params(axis="both", which="major", labelsize=17)
ax2_ch2[0].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch2[1].plot(dt_ch2_U, afe_ch2_U, color ='red')
ax2_ch2[1].set_ylabel('U [V]', fontsize=18, color='red')
ax2_ch2[1].tick_params(axis="both", which="major", labelsize=17)
ax2_ch2[1].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch2[2].plot(dt_ch2_I, afe_ch2_I, color ='red')
ax2_ch2[2].set_ylabel('I [nA]', fontsize=18, color='red')
ax2_ch2[2].tick_params(axis="both", which="major", labelsize=17)
ax2_ch2[2].tick_params(axis="both", which="minor", labelsize=14)

ticks_y = ticker.FuncFormatter(lambda x, pos: '{0:g}'.format(x/scale_y))
ax2_ch2[2].yaxis.set_major_formatter(ticks_y)

plt.show()
plt.close(fig_ch2)

df_caen_ch3 = pd.read_csv(dir_caen_path / 'dataCH3.csv', sep='\t')

fig_ch3, ax1_ch3 = plt.subplots(3,1)

afe_ch3_timestamp_T = pd.to_datetime(df_afe["15", "timestamp T", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch3_T = df_afe["15", "T", "master"]

afe_ch3_timestamp_U = pd.to_datetime(df_afe["15", "timestamp U", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch3_U = df_afe["15", "U", "master"]

afe_ch3_timestamp_I = pd.to_datetime(df_afe["15", "timestamp I", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch3_I = df_afe["15", "I", "master"]

x_ch3 = pd.to_datetime(df_caen_ch3.get("timestamp"), unit='s')
dt_afe_caen_ch3_timestamp_T = x_ch3[0] - afe_ch3_timestamp_T[0]
dt_afe_caen_ch3_timestamp_T = dt_afe_caen_ch3_timestamp_T.total_seconds()
dt_ch3_max_E = ((x_ch3 - x_ch3[0]).dt.total_seconds() + dt_afe_caen_ch3_timestamp_T)/sec_in_hour

dt_ch3_T = afe_ch3_timestamp_T - afe_ch3_timestamp_T[0]
dt_ch3_T = dt_ch3_T.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch3_U = afe_ch3_timestamp_U - afe_ch3_timestamp_U[0]
dt_ch3_U = dt_ch3_U.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch3_I = afe_ch3_timestamp_I - afe_ch3_timestamp_I[0]
dt_ch3_I = dt_ch3_I.astype("timedelta64[s]")/np.timedelta64(1, "h")

y_ch3 = df_caen_ch3.get("max")

ax1_ch3[0].set_title('Ch3/Master 15', fontsize=18)

x1_caen=x_ch3[0].strftime('%Y-%m-%d %H:%M')
ax1_ch3[0].text(0,1,x1_caen, fontsize=18, color='blue', transform=ax1_ch3[0].transAxes)

x1_afe=afe_ch3_timestamp_T[0].strftime('%Y-%m-%d %H:%M:%S')
ax1_ch3[0].text(0.7,1,x1_afe, fontsize=18, color='red', transform=ax1_ch3[0].transAxes)

ax1_ch3[0].set_xlabel('time [h]', fontsize=18)
ax1_ch3[0].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch3[0].plot(dt_ch3_max_E, y_ch3, color ='blue')

ax1_ch3[1].set_xlabel('time [h]', fontsize=18)
ax1_ch3[1].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch3[1].plot(dt_ch3_max_E, y_ch3, color ='blue')

ax1_ch3[2].set_xlabel('time [h]', fontsize=18)
ax1_ch3[2].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch3[2].plot(dt_ch3_max_E, y_ch3, color ='blue')

ax1_ch3[0].tick_params(axis="both", which="major", labelsize=17)
ax1_ch3[0].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch3[1].tick_params(axis="both", which="major", labelsize=17)
ax1_ch3[1].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch3[2].tick_params(axis="both", which="major", labelsize=17)
ax1_ch3[2].tick_params(axis="both", which="minor", labelsize=14)

condition_U = (afe_ch3_U > min_voltage)
print("incorect data Ch3/Master 15 U", afe_ch3_U[~condition_U])
afe_ch3_U = afe_ch3_U[condition_U]
dt_ch3_U = dt_ch3_U[condition_U]

mean_I = afe_ch3_I.mean()
stdev_I = afe_ch3_I.std()
condition_I = np.abs(afe_ch3_I - mean_I) < sigma_no * stdev_I
afe_ch3_I = afe_ch3_I[condition_I]
dt_ch3_I = dt_ch3_I[condition_I]

ax2_ch3 = list()
ax2_ch3.append(ax1_ch3[0].twinx())
ax2_ch3.append(ax1_ch3[1].twinx())
ax2_ch3.append(ax1_ch3[2].twinx())

ax2_ch3[0].plot(dt_ch3_T, afe_ch3_T, color ='red')
ax2_ch3[0].set_ylabel('T [C]', fontsize=18, color='red')
ax2_ch3[0].tick_params(axis="both", which="major", labelsize=17)
ax2_ch3[0].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch3[1].plot(dt_ch3_U, afe_ch3_U, color ='red')
ax2_ch3[1].set_ylabel('U [V]', fontsize=18, color='red')
ax2_ch3[1].tick_params(axis="both", which="major", labelsize=17)
ax2_ch3[1].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch3[2].plot(dt_ch3_I, afe_ch3_I, color ='red')
ax2_ch3[2].set_ylabel('I [nA]', fontsize=18, color='red')
ax2_ch3[2].tick_params(axis="both", which="major", labelsize=17)
ax2_ch3[2].tick_params(axis="both", which="minor", labelsize=14)

ticks_y = ticker.FuncFormatter(lambda x, pos: '{0:g}'.format(x/scale_y))
ax2_ch3[2].yaxis.set_major_formatter(ticks_y)

plt.show()
plt.close(fig_ch3)

df_caen_ch4 = pd.read_csv(dir_caen_path / 'dataCH4.csv', sep='\t')

fig_ch4, ax1_ch4 = plt.subplots(3,1)

afe_ch4_timestamp_T = pd.to_datetime(df_afe["45", "timestamp T", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch4_T = df_afe["45", "T", "slave"]

afe_ch4_timestamp_U = pd.to_datetime(df_afe["45", "timestamp U", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch4_U = df_afe["45", "U", "slave"]

afe_ch4_timestamp_I = pd.to_datetime(df_afe["45", "timestamp I", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch4_I = df_afe["45", "I", "slave"]

x_ch4 = pd.to_datetime(df_caen_ch4.get("timestamp"), unit='s')
dt_afe_caen_ch4_timestamp_T = x_ch4[0] - afe_ch4_timestamp_T[0]
dt_afe_caen_ch4_timestamp_T = dt_afe_caen_ch4_timestamp_T.total_seconds()
dt_ch4_max_E = ((x_ch4 - x_ch4[0]).dt.total_seconds() + dt_afe_caen_ch4_timestamp_T)/sec_in_hour

dt_ch4_T = afe_ch4_timestamp_T - afe_ch4_timestamp_T[0]
dt_ch4_T = dt_ch4_T.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch4_U = afe_ch4_timestamp_U - afe_ch4_timestamp_U[0]
dt_ch4_U = dt_ch4_U.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch4_I = afe_ch4_timestamp_I - afe_ch4_timestamp_I[0]
dt_ch4_I = dt_ch4_I.astype("timedelta64[s]")/np.timedelta64(1, "h")

y_ch4 = df_caen_ch4.get("max")

ax1_ch4[0].set_title('Ch4/Slave 45', fontsize=18)

x0_caen = x_ch4[0].strftime('%Y-%m-%d %H:%M')
ax1_ch4[0].text(0,1,x0_caen, fontsize=18, color='blue', transform=ax1_ch4[0].transAxes)

x0_afe = afe_ch4_timestamp_T[0].strftime('%Y-%m-%d %H:%M:%S')
ax1_ch4[0].text(0.7,1,x0_afe, fontsize=18, color='red', transform=ax1_ch4[0].transAxes)

ax1_ch4[0].set_xlabel('time [h]', fontsize=18)
ax1_ch4[0].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch4[0].plot(dt_ch4_max_E, y_ch4, color ='blue')

ax1_ch4[1].set_xlabel('time [h]', fontsize=18)
ax1_ch4[1].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch4[1].plot(dt_ch4_max_E, y_ch4, color ='blue')

ax1_ch4[2].set_xlabel('time [h]', fontsize=18)
ax1_ch4[2].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch4[2].plot(dt_ch4_max_E, y_ch4, color ='blue')

ax1_ch4[0].tick_params(axis="both", which="major", labelsize=17)
ax1_ch4[0].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch4[1].tick_params(axis="both", which="major", labelsize=17)
ax1_ch4[1].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch4[2].tick_params(axis="both", which="major", labelsize=17)
ax1_ch4[2].tick_params(axis="both", which="minor", labelsize=14)

condition_U = (afe_ch4_U > min_voltage)
print("incorect data Ch4/Slave 45 U", afe_ch4_U[~condition_U])
afe_ch4_U = afe_ch4_U[condition_U]
dt_ch4_U = dt_ch4_U[condition_U]

mean_I = afe_ch4_I.mean()
stdev_I = afe_ch4_I.std()
condition_I = np.abs(afe_ch4_I - mean_I) < sigma_no * stdev_I
afe_ch4_I = afe_ch4_I[condition_I]
dt_ch4_I = dt_ch4_I[condition_I]

ax2_ch4 = list()
ax2_ch4.append(ax1_ch4[0].twinx())
ax2_ch4.append(ax1_ch4[1].twinx())
ax2_ch4.append(ax1_ch4[2].twinx())

ax2_ch4[0].plot(dt_ch4_T, afe_ch4_T, color ='red')
ax2_ch4[0].set_ylabel('T [C]', fontsize=18, color='red')
ax2_ch4[0].tick_params(axis="both", which="major", labelsize=17)
ax2_ch4[0].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch4[1].plot(dt_ch4_U, afe_ch4_U, color ='red')
ax2_ch4[1].set_ylabel('U [V]', fontsize=18, color='red')
ax2_ch4[1].tick_params(axis="both", which="major", labelsize=17)
ax2_ch4[1].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch4[2].plot(dt_ch4_I, afe_ch4_I, color ='red')
ax2_ch4[2].set_ylabel('I [nA]', fontsize=18, color='red')
ax2_ch4[2].tick_params(axis="both", which="major", labelsize=17)
ax2_ch4[2].tick_params(axis="both", which="minor", labelsize=14)

ticks_y = ticker.FuncFormatter(lambda x, pos: '{0:g}'.format(x/scale_y))
ax2_ch4[2].yaxis.set_major_formatter(ticks_y)

plt.show()
plt.close(fig_ch4)


df_caen_ch5 = pd.read_csv(dir_caen_path / 'dataCH5.csv', sep='\t')

fig_ch5, ax1_ch5 = plt.subplots(3,1)

afe_ch5_timestamp_T = pd.to_datetime(df_afe["45", "timestamp T", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch5_T = df_afe["45", "T", "master"]

afe_ch5_timestamp_U = pd.to_datetime(df_afe["45", "timestamp U", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch5_U = df_afe["45", "U", "master"]

afe_ch5_timestamp_I = pd.to_datetime(df_afe["45", "timestamp I", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch5_I = df_afe["45", "I", "master"]

x_ch5 = pd.to_datetime(df_caen_ch5.get("timestamp"), unit='s')
dt_afe_caen_ch5_timestamp_T = x_ch5[0] - afe_ch5_timestamp_T[0]
dt_afe_caen_ch5_timestamp_T = dt_afe_caen_ch5_timestamp_T.total_seconds()
dt_ch5_max_E = ((x_ch5 - x_ch5[0]).dt.total_seconds() + dt_afe_caen_ch5_timestamp_T)/sec_in_hour

dt_ch5_T = afe_ch5_timestamp_T - afe_ch5_timestamp_T[0]
dt_ch5_T = dt_ch5_T.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch5_U = afe_ch5_timestamp_U - afe_ch5_timestamp_U[0]
dt_ch5_U = dt_ch5_U.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch5_I = afe_ch5_timestamp_I - afe_ch5_timestamp_I[0]
dt_ch5_I = dt_ch5_I.astype("timedelta64[s]")/np.timedelta64(1, "h")

y_ch5 = df_caen_ch5.get("max")

ax1_ch5[0].set_title('Ch5/Master 45', fontsize=18)

x1_caen=x_ch5[0].strftime('%Y-%m-%d %H:%M')
ax1_ch5[0].text(0,1,x1_caen, fontsize=18, color='blue', transform=ax1_ch5[0].transAxes)

x1_afe=afe_ch5_timestamp_T[0].strftime('%Y-%m-%d %H:%M:%S')
ax1_ch5[0].text(0.7,1,x1_afe, fontsize=18, color='red', transform=ax1_ch5[0].transAxes)

ax1_ch5[0].set_xlabel('time [h]', fontsize=18)
ax1_ch5[0].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch5[0].plot(dt_ch5_max_E, y_ch5, color ='blue')

ax1_ch5[1].set_xlabel('time [h]', fontsize=18)
ax1_ch5[1].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch5[1].plot(dt_ch5_max_E, y_ch5, color ='blue')

ax1_ch5[2].set_xlabel('time [h]', fontsize=18)
ax1_ch5[2].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch5[2].plot(dt_ch5_max_E, y_ch5, color ='blue')

ax1_ch5[0].tick_params(axis="both", which="major", labelsize=17)
ax1_ch5[0].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch5[1].tick_params(axis="both", which="major", labelsize=17)
ax1_ch5[1].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch5[2].tick_params(axis="both", which="major", labelsize=17)
ax1_ch5[2].tick_params(axis="both", which="minor", labelsize=14)

condition_U = (afe_ch5_U > min_voltage)
print("incorect data Ch5/Master 45 U", afe_ch5_U[~condition_U])
afe_ch5_U = afe_ch5_U[condition_U]
dt_ch5_U = dt_ch5_U[condition_U]

mean_I = afe_ch5_I.mean()
stdev_I = afe_ch5_I.std()
condition_I = np.abs(afe_ch5_I - mean_I) < sigma_no * stdev_I
afe_ch5_I = afe_ch5_I[condition_I]
dt_ch5_I = dt_ch5_I[condition_I]

ax2_ch5 = list()
ax2_ch5.append(ax1_ch5[0].twinx())
ax2_ch5.append(ax1_ch5[1].twinx())
ax2_ch5.append(ax1_ch5[2].twinx())

ax2_ch5[0].plot(dt_ch5_T, afe_ch5_T, color ='red')
ax2_ch5[0].set_ylabel('T [C]', fontsize=18, color='red')
ax2_ch5[0].tick_params(axis="both", which="major", labelsize=17)
ax2_ch5[0].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch5[1].plot(dt_ch5_U, afe_ch5_U, color ='red')
ax2_ch5[1].set_ylabel('U [V]', fontsize=18, color='red')
ax2_ch5[1].tick_params(axis="both", which="major", labelsize=17)
ax2_ch5[1].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch5[2].plot(dt_ch5_I, afe_ch5_I, color ='red')
ax2_ch5[2].set_ylabel('I [nA]', fontsize=18, color='red')
ax2_ch5[2].tick_params(axis="both", which="major", labelsize=17)
ax2_ch5[2].tick_params(axis="both", which="minor", labelsize=14)

ticks_y = ticker.FuncFormatter(lambda x, pos: '{0:g}'.format(x/scale_y))
ax2_ch5[2].yaxis.set_major_formatter(ticks_y)

plt.show()
plt.close(fig_ch5)

df_caen_ch6 = pd.read_csv(dir_caen_path / 'dataCH6.csv', sep='\t')

fig_ch6, ax1_ch6 = plt.subplots(3,1)

afe_ch6_timestamp_T = pd.to_datetime(df_afe["17", "timestamp T", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch6_T = df_afe["17", "T", "slave"]

afe_ch6_timestamp_U = pd.to_datetime(df_afe["17", "timestamp U", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch6_U = df_afe["17", "U", "slave"]

afe_ch6_timestamp_I = pd.to_datetime(df_afe["17", "timestamp I", "slave"], format='%Y-%m-%d %H:%M:%S')
afe_ch6_I = df_afe["17", "I", "slave"]

x_ch6 = pd.to_datetime(df_caen_ch6.get("timestamp"), unit='s')
dt_afe_caen_ch6_timestamp_T = x_ch6[0] - afe_ch6_timestamp_T[0]
dt_afe_caen_ch6_timestamp_T = dt_afe_caen_ch6_timestamp_T.total_seconds()
dt_ch6_max_E = ((x_ch6 - x_ch6[0]).dt.total_seconds() + dt_afe_caen_ch6_timestamp_T)/sec_in_hour

dt_ch6_T = afe_ch6_timestamp_T - afe_ch6_timestamp_T[0]
dt_ch6_T = dt_ch6_T.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch6_U = afe_ch6_timestamp_U - afe_ch6_timestamp_U[0]
dt_ch6_U = dt_ch6_U.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch6_I = afe_ch6_timestamp_I - afe_ch6_timestamp_I[0]
dt_ch6_I = dt_ch6_I.astype("timedelta64[s]")/np.timedelta64(1, "h")

y_ch6 = df_caen_ch6.get("max")

ax1_ch6[0].set_title('Ch6/Slave 17', fontsize=18)

x0_caen = x_ch6[0].strftime('%Y-%m-%d %H:%M')
ax1_ch6[0].text(0,1,x0_caen, fontsize=18, color='blue', transform=ax1_ch6[0].transAxes)

x0_afe = afe_ch6_timestamp_T[0].strftime('%Y-%m-%d %H:%M:%S')
ax1_ch6[0].text(0.7,1,x0_afe, fontsize=18, color='red', transform=ax1_ch6[0].transAxes)

ax1_ch6[0].set_xlabel('time [h]', fontsize=18)
ax1_ch6[0].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch6[0].plot(dt_ch6_max_E, y_ch6, color ='blue')

ax1_ch6[1].set_xlabel('time [h]', fontsize=18)
ax1_ch6[1].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch6[1].plot(dt_ch6_max_E, y_ch6, color ='blue')

ax1_ch6[2].set_xlabel('time [h]', fontsize=18)
ax1_ch6[2].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch6[2].plot(dt_ch6_max_E, y_ch6, color ='blue')

ax1_ch6[0].tick_params(axis="both", which="major", labelsize=17)
ax1_ch6[0].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch6[1].tick_params(axis="both", which="major", labelsize=17)
ax1_ch6[1].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch6[2].tick_params(axis="both", which="major", labelsize=17)
ax1_ch6[2].tick_params(axis="both", which="minor", labelsize=14)

condition_U = (afe_ch6_U > min_voltage)
print("incorect data Ch6/Slave 17 U", afe_ch6_U[~condition_U])
afe_ch6_U = afe_ch6_U[condition_U]
dt_ch6_U = dt_ch6_U[condition_U]

mean_I = afe_ch6_I.mean()
stdev_I = afe_ch6_I.std()
condition_I = np.abs(afe_ch6_I - mean_I) < sigma_no * stdev_I
afe_ch6_I = afe_ch6_I[condition_I]
dt_ch6_I = dt_ch6_I[condition_I]

ax2_ch6 = list()
ax2_ch6.append(ax1_ch6[0].twinx())
ax2_ch6.append(ax1_ch6[1].twinx())
ax2_ch6.append(ax1_ch6[2].twinx())

ax2_ch6[0].plot(dt_ch6_T, afe_ch6_T, color ='red')
ax2_ch6[0].set_ylabel('T [C]', fontsize=18, color='red')
ax2_ch6[0].tick_params(axis="both", which="major", labelsize=17)
ax2_ch6[0].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch6[1].plot(dt_ch6_U, afe_ch6_U, color ='red')
ax2_ch6[1].set_ylabel('U [V]', fontsize=18, color='red')
ax2_ch6[1].tick_params(axis="both", which="major", labelsize=17)
ax2_ch6[1].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch6[2].plot(dt_ch6_I, afe_ch6_I, color ='red')
ax2_ch6[2].set_ylabel('I [nA]', fontsize=18, color='red')
ax2_ch6[2].tick_params(axis="both", which="major", labelsize=17)
ax2_ch6[2].tick_params(axis="both", which="minor", labelsize=14)

ticks_y = ticker.FuncFormatter(lambda x, pos: '{0:g}'.format(x/scale_y))
ax2_ch6[2].yaxis.set_major_formatter(ticks_y)

plt.show()
plt.close(fig_ch6)


df_caen_ch7 = pd.read_csv(dir_caen_path / 'dataCH7.csv', sep='\t')

fig_ch7, ax1_ch7 = plt.subplots(3,1)

afe_ch7_timestamp_T = pd.to_datetime(df_afe["17", "timestamp T", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch7_T = df_afe["17", "T", "master"]

afe_ch7_timestamp_U = pd.to_datetime(df_afe["17", "timestamp U", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch7_U = df_afe["17", "U", "master"]

afe_ch7_timestamp_I = pd.to_datetime(df_afe["17", "timestamp I", "master"], format='%Y-%m-%d %H:%M:%S')
afe_ch7_I = df_afe["17", "I", "master"]

x_ch7 = pd.to_datetime(df_caen_ch7.get("timestamp"), unit='s')
dt_afe_caen_ch7_timestamp_T = x_ch7[0] - afe_ch7_timestamp_T[0]
dt_afe_caen_ch7_timestamp_T = dt_afe_caen_ch7_timestamp_T.total_seconds()
dt_ch7_max_E = ((x_ch7 - x_ch7[0]).dt.total_seconds() + dt_afe_caen_ch7_timestamp_T)/sec_in_hour

dt_ch7_T = afe_ch7_timestamp_T - afe_ch7_timestamp_T[0]
dt_ch7_T = dt_ch7_T.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch7_U = afe_ch7_timestamp_U - afe_ch7_timestamp_U[0]
dt_ch7_U = dt_ch7_U.astype("timedelta64[s]")/np.timedelta64(1, "h")

dt_ch7_I = afe_ch7_timestamp_I - afe_ch7_timestamp_I[0]
dt_ch7_I = dt_ch7_I.astype("timedelta64[s]")/np.timedelta64(1, "h")

y_ch7 = df_caen_ch7.get("max")

ax1_ch7[0].set_title('Ch7/Master 17', fontsize=18)

x1_caen=x_ch7[0].strftime('%Y-%m-%d %H:%M')
ax1_ch7[0].text(0,1,x1_caen, fontsize=18, color='blue', transform=ax1_ch7[0].transAxes)

x1_afe=afe_ch7_timestamp_T[0].strftime('%Y-%m-%d %H:%M:%S')
ax1_ch7[0].text(0.7,1,x1_afe, fontsize=18, color='red', transform=ax1_ch7[0].transAxes)

ax1_ch7[0].set_xlabel('time [h]', fontsize=18)
ax1_ch7[0].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch7[0].plot(dt_ch7_max_E, y_ch7, color ='blue')

ax1_ch7[1].set_xlabel('time [h]', fontsize=18)
ax1_ch7[1].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch7[1].plot(dt_ch7_max_E, y_ch7, color ='blue')

ax1_ch7[2].set_xlabel('time [h]', fontsize=18)
ax1_ch7[2].set_ylabel('max E', fontsize=18, color='blue')

ax1_ch7[2].plot(dt_ch7_max_E, y_ch7, color ='blue')

ax1_ch7[0].tick_params(axis="both", which="major", labelsize=17)
ax1_ch7[0].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch7[1].tick_params(axis="both", which="major", labelsize=17)
ax1_ch7[1].tick_params(axis="both", which="minor", labelsize=14)

ax1_ch7[2].tick_params(axis="both", which="major", labelsize=17)
ax1_ch7[2].tick_params(axis="both", which="minor", labelsize=14)

condition_U = (afe_ch7_U > min_voltage)
print("incorect data Ch7/Master 17 U", afe_ch7_U[~condition_U])
afe_ch7_U = afe_ch7_U[condition_U]
dt_ch7_U = dt_ch7_U[condition_U]

mean_I = afe_ch7_I.mean()
stdev_I = afe_ch7_I.std()
condition_I = np.abs(afe_ch7_I - mean_I) < sigma_no * stdev_I
afe_ch7_I = afe_ch7_I[condition_I]
dt_ch7_I = dt_ch7_I[condition_I]

ax2_ch7 = list()
ax2_ch7.append(ax1_ch7[0].twinx())
ax2_ch7.append(ax1_ch7[1].twinx())
ax2_ch7.append(ax1_ch7[2].twinx())

ax2_ch7[0].plot(dt_ch7_T, afe_ch7_T, color ='red')
ax2_ch7[0].set_ylabel('T [C]', fontsize=18, color='red')
ax2_ch7[0].tick_params(axis="both", which="major", labelsize=17)
ax2_ch7[0].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch7[1].plot(dt_ch7_U, afe_ch7_U, color ='red')
ax2_ch7[1].set_ylabel('U [V]', fontsize=18, color='red')
ax2_ch7[1].tick_params(axis="both", which="major", labelsize=17)
ax2_ch7[1].tick_params(axis="both", which="minor", labelsize=14)

ax2_ch7[2].plot(dt_ch7_I, afe_ch7_I, color ='red')
ax2_ch7[2].set_ylabel('I [nA]', fontsize=18, color='red')
ax2_ch7[2].tick_params(axis="both", which="major", labelsize=17)
ax2_ch7[2].tick_params(axis="both", which="minor", labelsize=14)

ticks_y = ticker.FuncFormatter(lambda x, pos: '{0:g}'.format(x/scale_y))
ax2_ch7[2].yaxis.set_major_formatter(ticks_y)

plt.show()
plt.close(fig_ch7)