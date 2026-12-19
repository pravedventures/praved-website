/*
  VEDZO SHOP SETTINGS AND PRODUCTS
  This is the only file you need to edit to run the shop.

  To add a product: copy one { ... } block in "products", change the details,
  and put its photo in the img/products/ folder (square photos look best, about 1000 x 1000).
*/
window.VEDZO = {

  // ===== How customers pay =====
  // 'order'    = customers send their order on WhatsApp or by email, then pay by UPI (use this now).
  // 'razorpay' = "Buy now" opens Razorpay checkout. Each product needs its Razorpay Payment Button id
  //              (starts with pl_) or a Razorpay payment link in "razorpay" below.
  //              A product without one keeps the WhatsApp/email order button.
  PAYMENT_MODE: 'order',

  // ===== Contact =====
  EMAIL: 'info@praved.co.in',
  // Official WhatsApp number, digits only with country code, e.g. '919800000000'.
  // Leave empty to hide WhatsApp everywhere. Never put a personal number here.
  PHONE: '',

  // ===== UPI (optional) =====
  // Business UPI ID, e.g. 'vedzo@okaxis'. Leave empty and the shop says
  // "we send payment details when we confirm your order".
  UPI_ID: '',
  UPI_NAME: 'PraVed Ventures',
  // A photo of your business UPI QR code, e.g. 'img/upi-qr.png'. Leave empty to hide.
  UPI_QR: '',

  // ===== Shop notes =====
  DELIVERY_NOTE: 'We confirm the delivery charge and expected date when we reply to your order.',
  MAIN_SITE: 'https://praved.co.in/',
  INSTAGRAM: 'https://www.instagram.com/praved_ventures/',

  categories: [
    { id: 'home',   name: 'Home & kitchen',  note: 'Mugs, jars, little helpers', color: '#7B5EA7' },
    { id: 'snacks', name: 'Snacks & treats', note: 'Small-batch favourites',     color: '#C98A63' },
    { id: 'care',   name: 'Self-care',       note: 'Soaps, oils, candles',       color: '#3D8B5A' },
    { id: 'gifts',  name: 'Gifts',           note: 'Ready to send, wrapped',     color: '#0F3D47' }
  ],

  // price and mrp are in rupees. mrp is optional (shows as a struck-out price).
  // img is optional; without it the product shows a drawing (art: mug, jar, candle or gift).
  // sample: true marks a demo product: the shop shows a "preview" banner and won't take orders for it.
  // Delete sample: true for real products.
  products: [
    {
      id: 'morning-mug', sample: true,
      name: 'Morning mug, matte purple', category: 'home', price: 349, mrp: 399,
      img: '', art: 'mug', bg: '#EFE8F7',
      desc: 'A sturdy ceramic mug with a soft matte finish, sized for a big morning coffee.',
      details: ['Ceramic, 350 ml', 'Microwave and dishwasher safe', 'Packed in a gift-ready box'],
      razorpay: ''
    },
    {
      id: 'banana-chips', sample: true,
      name: 'Banana chips, Kerala style', category: 'snacks', price: 199,
      img: '', art: 'jar', bg: '#FBEBD3',
      desc: 'Thin, crisp nendran banana chips fried in coconut oil, the way they are made at home in Kerala.',
      details: ['250 g sealed jar', 'Fried in coconut oil', 'Best within 60 days'],
      razorpay: ''
    },
    {
      id: 'soy-candle', sample: true,
      name: 'Soy candle, coconut and lime', category: 'care', price: 449,
      img: '', art: 'candle', bg: '#E2F1E7',
      desc: 'A clean-burning soy wax candle with a fresh coconut and lime scent.',
      details: ['Soy wax, cotton wick', 'About 30 hours burn time', 'Reusable glass jar'],
      razorpay: ''
    },
    {
      id: 'thank-you-box', sample: true,
      name: 'Little thank-you gift box', category: 'gifts', price: 799,
      img: '', art: 'gift', bg: '#DCE7EA',
      desc: 'A small wrapped box of our favourites with a handwritten note, ready to send.',
      details: ['Mug, chips and a mini candle', 'Handwritten note included', 'Ships wrapped'],
      razorpay: ''
    }
  ]
};
