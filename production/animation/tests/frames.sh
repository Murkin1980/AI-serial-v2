set -eu
ffmpeg -v error -y -i "$1" -vf "select='eq(n,0)+eq(n,9)+eq(n,47)+eq(n,79)+eq(n,175)+eq(n,199)+eq(n,223)+eq(n,239)',crop=152:110:340:340,tile=4x2" -frames:v 1 evidence/face.png
ffmpeg -v error -y -i "$2" -vf "select='eq(n,11)+eq(n,16)+eq(n,21)+eq(n,32)+eq(n,43)+eq(n,54)+eq(n,60)+eq(n,65)+eq(n,76)',scale=208:-1,tile=3x3" -frames:v 1 evidence/body.jpg
