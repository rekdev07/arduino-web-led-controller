const ledColor = document.getElementById("led-color");
const ledLight = document.getElementById("led-light");

const componentToHex = (comp) => {
  const hex = comp.toString(16);
  return hex.length == 1 ? `0${hex}` : hex;
};

const RGBToHex = (rgb) => {
  const redHex = componentToHex(rgb.red);
  const greenHex = componentToHex(rgb.green);
  const blueHex = componentToHex(rgb.blue);

  return `#${redHex}${greenHex}${blueHex}`;
};

const hexToRGB = (hex) => {
  const red = parseInt(hex.slice(1, 3), 16);
  const green = parseInt(hex.slice(3, 5), 16);
  const blue = parseInt(hex.slice(5, 7), 16);

  return { red, green, blue };
};

const api = async (apiUrl, route, method, data = {}) => {
  const options = {
    method: method,
    headers: {
      "Content-Type": "application/json",
    },
    body: method !== "GET" ? JSON.stringify(data) : null,
  };

  const request = await fetch(`${apiUrl}${route}`, options);

  if (!request.ok) {
    console.log("An error has occured");
  }

  const response = await request.json();

  return response;
};

const init = async () => {
  const storedColor = await api(config.apiUrl, "/get/", "GET");

  const red = storedColor.red;
  const green = storedColor.green;
  const blue = storedColor.blue;

  ledColor.value = RGBToHex(storedColor);
  ledLight.style.fill = `rgb(${red},${green},${blue})`;
};

const setColor = async (rgb) => {
  const response = await api(config.apiUrl, "/set/", "POST", rgb);
};

ledColor.addEventListener("change", async (e) => {
  const hex = e.target.value;

  ledLight.style.fill = hex;

  const rgb = hexToRGB(hex);

  await setColor(rgb);
});

init();
