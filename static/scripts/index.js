let map = document.getElementById("map");
const weatherImg = document.getElementById("weatherIcon");
const mainWeather = document.getElementById("mainWeather");
const sunRise = document.getElementById("sunRise");
const sunSet = document.getElementById("sunSet");
const temp = document.getElementById("temp");
const humidity = document.getElementById("humidity");
const uvi = document.getElementById("uvi");
const wind = document.getElementById("wind");

const weather = async () => {
  fetch("/weather")
    .then((res) => {
      return res.json();
    })
    .then((data) => {
      weatherImg.src = data.icon;
      mainWeather.innerHTML = data.main;
      sunRise.innerHTML = data.sunrise;
      sunSet.innerHTML = data.sunset;
      temp.innerHTML = data.temp;
      humidity.innerHTML = data.humidity;
      uvi.innerHTML = data.uvi;
      wind.innerHTML = data.wind;
    })
    .catch((error) => {
      console.log(error);
    });
};

const initMap = async () => {
  fetch("/map")
    .then((res) => {
      return res.json();
    })
    .then(async (data) => {
      map.src = data;
    });
};

initMap();
weather();
