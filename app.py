from flask import Flask, render_template

# Flask 애플리케이션 초기화
app = Flask(__name__)

# 홈 화면 라우팅 - 랜딩 페이지
@app.route('/')
def home():
    return render_template('home.html')

# 국어 과목 페이지 라우팅
@app.route('/korean')
def korean():
    return render_template('korean.html')

# 수학 과목 페이지 라우팅
@app.route('/math')
def math():
    return render_template('math.html')

# 사회 과목 페이지 라우팅
@app.route('/social')
def social():
    return render_template('social.html')

# 과학 과목 페이지 라우팅
@app.route('/science')
def science():
    return render_template('science.html')

if __name__ == '__main__':
    # 디버그 모드로 서버 실행
    app.run(debug=True, host='127.0.0.1', port=5000)
