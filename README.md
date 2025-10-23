sudo docker stop translator && sudo docker rm translator && sudo docker build -t translator-fr-en . && sudo docker run -d -p 7070:7070 --name translator translator-fr-en
