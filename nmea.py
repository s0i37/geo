#!/usr/bin/python3
import pynmea2
import time
import socket
from sys import argv

ip = argv[1]
port = int(argv[2])
s = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

def lat_sd_to_dm(latitude):
	if latitude < 0:
		lat_dir = 'S'
	else:
		lat_dir = 'N'
	lat = ('%010.5f' % (abs(int(latitude)) * 100 + (abs(latitude) % 1.0) * 60)).rstrip('0')
	return lat_dir,lat

def lon_sd_to_dm(longitude):
	if longitude < 0:
		lon_dir = 'W'
	else:
		lon_dir = 'E'
	lon = ('%011.5f' % (abs(int(longitude)) * 100 + (abs(longitude) % 1.0) * 60)).rstrip('0')
	return lon_dir,lon

while True:
	line = input()
	try:
		datetime,lat,lon = line.split()
		print(lat,lon)
		lat_dir,lat = lat_sd_to_dm(float(lat))
		lon_dir,lon = lon_sd_to_dm(float(lon))
		gga = pynmea2.GGA('GP', 'GGA', (time.strftime("%H%M%S"), lat, lat_dir, lon, lon_dir, '1', '04', '2.6', '1.00', 'M', '-33.9', 'M', '', '0000'))
		rmc = pynmea2.RMC('GP', 'RMC', (time.strftime("%H%M%S"), 'A',  lat, lat_dir, lon, lon_dir, '0', '0.0', time.strftime("%d%m%y"), 'A'))
		for nmea in [gga,rmc]:
			print(str(nmea))
			s.sendto((str(nmea)+"\n").encode(), (ip, port))
	except:
		print(line)

#http://yug-gps.narod.ru/docs/000x/st007.htm
