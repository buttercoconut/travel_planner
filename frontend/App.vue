<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>여행 플래너</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/normalize.css@8.0.1/normalize.css" />
  <style>
    body { font-family: Arial, sans-serif; margin: 0; padding: 0; }
    #app { min-height: 100vh; display: flex; flex-direction: column; }
    nav { background: #42b983; padding: 10px; color: white; }
    nav a { color: white; margin-right: 15px; text-decoration: none; }
  </style>
</head>
<body>
  <div id="app">
    <nav>
      <router-link to="/">홈</router-link>
      <router-link to="/products">상품</router-link>
      <router-link to="/booking">예약</router-link>
    </nav>
    <router-view />
  </div>
  <script type="module" src="/main.ts"></script>
</body>
</html>
