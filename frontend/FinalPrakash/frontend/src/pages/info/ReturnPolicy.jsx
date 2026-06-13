const ReturnPolicy = () => {
  return (
    <div className="min-h-screen bg-black text-white pt-[100px] pb-10 px-5">
      <div className="container mx-auto max-w-4xl bg-[#111] p-8 rounded-lg border border-gray-800">
        <h1 className="text-3xl font-bold mb-6 text-emerald-400">Return & Refund Policy</h1>

        <div className="space-y-6 text-gray-300 leading-relaxed">
        <p>At Prakash Traders, we strive to ensure that every product delivered meets the highest quality standards. However, if you are not satisfied with your purchase, we are here to help.</p>
        
          <section>
            <h2 className="text-xl font-bold text-white mb-2">1. Return Eligibility</h2>
            <p>We accept returns under the following conditions:</p>
            <ul className="list-disc pl-5 mt-2 space-y-1">
              <li>Returns are accepted within 3 days from the date of delivery.</li>
              <li>The product must be unused, in its original condition, and returned with original packaging, accessories, and invoice.</li>
              <li>Products showing signs of use, damage, or tampering will not be eligible for return or replacement.</li>
              <li>Personal hygiene products such as trimmers, grooming devices, personal care appliances, or similar items are not eligible for return or replacement due to hygiene and safety reasons, even if unopened.</li>
            </ul>
          </section>

          <section>
            <h2 className="text-xl font-bold text-white mb-2">2. Inspection Process</h2>
            <ul className="list-disc pl-5 mt-2 space-y-1">
              <li>All returned items will undergo a thorough quality check by our team.</li>
              <li>Refunds or replacements will be processed only after successful inspection and approval.</li>
            </ul>
          </section>

          <section>
            <h2 className="text-xl font-bold text-white mb-2">3. Refunds</h2>
             <ul className="list-disc pl-5 mt-2 space-y-1">
              <li>Once approved, refunds will be initiated to the original mode of payment.</li>
              <li>Refund processing time may take 7–10 business days, depending on your bank/payment provider.</li>
            </ul>
          </section>

           <section>
            <h2 className="text-xl font-bold text-white mb-2">3. Replacements</h2>
             <ul className="list-disc pl-5 mt-2 space-y-1">
              <li>Replacement will be provided subject to stock availability.</li>
              <li>If the replacement product is unavailable, a refund will be issued after inspection approval.</li>
            </ul>
          </section>

          <section>
            <h2 className="text-xl font-bold text-white mb-2">2. Non-Returnable Items</h2>
            <p>The following items are not eligible for return or refund:</p>
            <ul className="list-disc pl-5 mt-2 space-y-1">
              <li>Products damaged due to misuse or negligence.</li>
              <li>Customized or special-order items.</li>
              <li>Products returned after the 3-day return window.</li>
              <li>Personal hygiene items including but not limited to trimmers, grooming kits, personal care appliances, and similar products, due to hygiene concerns</li>
            </ul>
          </section>

          <section>
            <h2 className="text-xl font-bold text-white mb-2">4. Contact Us</h2>
            <p>To initiate a return, please contact us at <span className="text-emerald-400">support@prakashtraders.com</span> within 3 days of receiving the product, along with your order details and reason for return.</p>
          </section>
        </div>
      </div>
    </div>
  );
};

export default ReturnPolicy;
