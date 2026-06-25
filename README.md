[Русская версия](README_ru.md)

# Geolocation

## nmea.py
Convert latitude, longitude into nmea stream, which can be sent to `gpsd` and set an arbitrary geoposition:
```
gpsd -n -N 'udp://*:2947'
echo time 56 60 | ./nmea.py 127.0.0.1 2947
gpsmon
```

Using your android phone as a GPS coordinate source:
```
termux-location -r last -p gps | grep -e lat -e lon | awk '{print $2}' | tr -d '\n' | tr , ' ' | ./nmea.py $laptop 2947
```

When GPS coordinates are not available (inside a building or are jammed), you can use your phone as a source of LBS coordinates (terrestrial signal sources: gsm, wifi):
```
termux-location -r last -p network | grep -e lat -e lon | awk '{print $2}' | tr -d '\n' | tr , ' ' | ./nmea.py $laptop 2947
```

## location.html
You can get location information using `html5` and any mobile browser (preferably `chrome`). The location.html page contains 4 ways to determine coordinates in space and will send coordinates to the specified `websocket` address, which can be picked up from the console and sent to `gpsd` as follows:
```
websocat -b ws-l:0.0.0.0:5555 - | ./nmea.py 127.0.0.1 2947
```

### GPS
Typical outdoor location detection:

![GPS](demo/gps.gif)

### LBS
Determining location on the street (in the absence of GPS) or inside public buildings:

![LBS](demo/lbs.gif)

### Manual (touch)
Manually indicating the location on the map (in the absence of GPS and LBS) inside private premises:

![Touch](demo/touch.gif)

### AR
Automatic indoor tracking using orientation (3DoF) and acceleration and camera sensors (6DoF):

![AR](demo/ar.gif)
