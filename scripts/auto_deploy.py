import os

print("Restarting Kubernetes deployment...")
os.system("kubectl rollout restart deployment devops-app")

