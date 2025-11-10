There are three programs here:

1. Offensive: This program tries to send commands to any one of the ips in zlist(you will be asked which one you want to send commands to)
2. Passive: This program will be conctacted by the victim system once, so that its IP could be added to zlist(so offensive can do its job)
3. Victim: This program contacts passive once, to give the intruder the IP, then if the intruder feels like it, they can send commands using offensive.

I wrote this in like 30 mins, some things that i might change are:

1. Implementation wont entirely be in python.
2. the victim side code will be more sneaky
3. there will be an option to send the same command to multiple computers at the same time
