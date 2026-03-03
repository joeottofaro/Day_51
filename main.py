import speed_test

speed_test = speed_test.InternetSpeedTest()

speed_test.run_speedtest()

print(speed_test.down)
print(speed_test.up)