# Requirement:
# একটি dictionary বানান vm নামে
# Key থাকবে:
# "name" → "ubuntu-server"
# "state" → "off"
# তারপর "state" এর value "on" করে update করবেন
# শেষে পুরো dictionary print করবেন
vm = {
    "name": "ubuntu-server",
    "state": "off"
}
vm["state"]= "on"
print(vm)