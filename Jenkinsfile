pipeline {
    agent any

    environment {
        SEED = '15'
        PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
    }

    stages {
        stage('Test seed 15') {
            steps {
                echo "Running Jenkins pipeline with SEED=${SEED}"

                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install pytest ruff'

                sh '.venv/bin/ruff check .'
                sh '.venv/bin/pytest -q'

                sh '.venv/bin/python -c "from fleet import mgmt_port; print(mgmt_port(3))"'
            }
        }
    }

    post {
        always {
            echo "Jenkins pipeline completed for seed ${SEED}"
        }
    }
}
