const button = document.querySelector('#light')

button.addEventListener('click', () => {
  const isNight = document.documentElement.classList.toggle('night')
  button.textContent = isNight ? 'Make it day' : 'Make it night'
})
